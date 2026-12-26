package cli

import (
	"bytes"
	"crypto/rand"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"io/fs"
	"os"
	"path/filepath"
	"strings"
)

// Keep extension fields and full JSON number precision when editing manifests.
type object = map[string]any

func str(m object, key string) string { s, _ := m[key].(string); return s }

func read(r *os.Root, path string) (object, error) {
	data, err := r.ReadFile(path)
	if err != nil {
		return nil, err
	}
	dec := json.NewDecoder(bytes.NewReader(data))
	dec.UseNumber()
	var m object
	if err := dec.Decode(&m); err != nil {
		return nil, fmt.Errorf("%s: %w", path, err)
	}
	if m == nil || dec.Decode(new(any)) != io.EOF {
		return nil, fmt.Errorf("%s: expected one JSON object", path)
	}
	return m, nil
}

// Publish complete files only. Hard-link creation cannot overwrite a concurrent init.
func save(r *os.Root, path string, m object, create bool) error {
	data, err := json.MarshalIndent(m, "", "  ")
	if err != nil {
		return err
	}
	mode := fs.FileMode(0644)
	if !create {
		info, err := r.Lstat(path)
		if err != nil {
			return err
		}
		if !info.Mode().IsRegular() {
			return fmt.Errorf("%s must be a regular file", path)
		}
		mode = info.Mode().Perm()
	}
	tmp := path + "." + rand.Text()
	f, err := r.OpenFile(tmp, os.O_CREATE|os.O_EXCL|os.O_WRONLY, mode)
	if err != nil {
		return err
	}
	defer r.Remove(tmp)
	_, err = f.Write(append(data, '\n'))
	closeErr := f.Close()
	if err != nil {
		return err
	}
	if closeErr != nil {
		return closeErr
	}
	if create {
		return r.Link(tmp, path)
	}
	return r.Rename(tmp, path)
}

func (o *options) metadata() object {
	m := object{}
	if o.description != "" {
		m["description"] = o.description
	}
	if o.version != "" {
		m["version"] = o.version
	}
	return m
}

func absent(path string) error {
	_, err := os.Lstat(path)
	if errors.Is(err, fs.ErrNotExist) {
		return nil
	}
	if err != nil {
		return err
	}
	return fmt.Errorf("%s already exists", path)
}

func directory(r *os.Root, path string) error {
	if err := r.Mkdir(path, 0755); err != nil && !errors.Is(err, fs.ErrExist) {
		return err
	}
	return realDir(r, path)
}

func realDir(r *os.Root, path string) error {
	info, err := r.Lstat(path)
	if err != nil {
		return err
	}
	if !info.IsDir() {
		return fmt.Errorf("%s must be a directory, not a symlink or file", path)
	}
	return nil
}

func (o *options) initMarket(path string) error {
	abs, err := filepath.Abs(path)
	if err != nil {
		return err
	}
	if o.name == "" {
		o.name = filepath.Base(abs)
	}
	owner := object{"name": o.owner}
	if o.email != "" {
		owner["email"] = o.email
	}
	m := object{"name": o.name, "owner": owner, "plugins": []any{}}
	if meta := o.metadata(); len(meta) > 0 {
		m["metadata"] = meta
	}
	if err := header(m); err != nil {
		return err
	}
	if err := absent(filepath.Join(path, o.market())); err != nil {
		return err
	}
	if !o.dry {
		if err := os.MkdirAll(path, 0755); err != nil {
			return err
		}
	}
	r, err := os.OpenRoot(path)
	if o.dry && errors.Is(err, fs.ErrNotExist) {
		return nil
	}
	if err != nil {
		return err
	}
	defer r.Close()
	for _, d := range []string{"plugins", o.dir()} {
		if o.dry {
			if err := realDir(r, d); err != nil && !errors.Is(err, fs.ErrNotExist) {
				return err
			}
			continue
		}
		if err := directory(r, d); err != nil {
			return err
		}
	}
	if o.dry {
		return nil
	}
	keep, err := r.OpenFile("plugins/.gitkeep", os.O_CREATE|os.O_EXCL|os.O_WRONLY, 0644)
	if err == nil {
		if err := keep.Close(); err != nil {
			return err
		}
	} else if !errors.Is(err, fs.ErrExist) {
		return err
	}
	return save(r, o.market(), m, true)
}

func (o *options) initPlugin(name string) error {
	if !validName(name) {
		return fmt.Errorf("invalid plugin name %q", name)
	}
	path := filepath.Join("plugins", name)
	if err := absent(path); err != nil {
		return err
	}
	dirs := []string{o.dir()}
	files := map[string]object{}
	for _, component := range o.with {
		switch component {
		case "skills", "commands", "agents", "output-styles":
			dirs = append(dirs, component)
		case "hooks":
			dirs = append(dirs, "hooks")
			files["hooks/hooks.json"] = object{"hooks": object{}}
		case "mcp":
			files[".mcp.json"] = object{"mcpServers": object{}}
		case "lsp":
			files[".lsp.json"] = object{}
		default:
			return fmt.Errorf("unknown component %q", component)
		}
	}
	root, err := os.OpenRoot(".")
	if err != nil {
		return err
	}
	defer root.Close()
	if o.dry {
		err := realDir(root, "plugins")
		if errors.Is(err, fs.ErrNotExist) {
			return nil
		}
		return err
	}
	if err := directory(root, "plugins"); err != nil {
		return err
	}
	if err := root.Mkdir(path, 0755); err != nil {
		return err
	}
	r, err := root.OpenRoot(path)
	if err != nil {
		return err
	}
	defer r.Close()
	for _, d := range dirs {
		if err := directory(r, d); err != nil {
			return err
		}
		if d != o.dir() && d != "hooks" {
			if err := r.WriteFile(d+"/.gitkeep", nil, 0644); err != nil {
				return err
			}
		}
	}
	for file, m := range files {
		if err := save(r, file, m, true); err != nil {
			return err
		}
	}
	m := o.metadata()
	m["name"] = name
	return save(r, o.manifest(), m, true)
}

func (o *options) register(path string) error {
	r, err := os.OpenRoot(".")
	if err != nil {
		return err
	}
	defer r.Close()
	m, err := read(r, o.market())
	if err != nil {
		return err
	}
	if err := header(m); err != nil {
		return err
	}
	entry, err := o.entry(r, path)
	if err != nil {
		return err
	}
	m["plugins"] = append(m["plugins"].([]any), entry)
	if err := header(m); err != nil {
		return err
	}
	if o.dry {
		return nil
	}
	return save(r, o.market(), m, false)
}

func (o *options) remove(name string) error {
	r, err := os.OpenRoot(".")
	if err != nil {
		return err
	}
	defer r.Close()
	m, err := read(r, o.market())
	if err != nil {
		return err
	}
	if err := header(m); err != nil {
		return err
	}
	entries := m["plugins"].([]any)
	for i, v := range entries {
		e := v.(object)
		if str(e, "name") != name {
			continue
		}
		path := "plugins/" + name
		if o.del {
			if str(e, "source") != "./"+path {
				return fmt.Errorf("deletion requires source ./%s", path)
			}
			for _, d := range []string{"plugins", path, o.dir(), path + "/" + o.dir()} {
				if err := realDir(r, d); err != nil {
					return err
				}
			}
			p, err := read(r, path+"/"+o.manifest())
			if err != nil {
				return err
			}
			if str(p, "name") != name {
				return fmt.Errorf("plugin identity mismatch")
			}
			for j, other := range entries {
				s := strings.ToLower(strings.TrimPrefix(str(other.(object), "source"), "./"))
				if i != j && s != "" && (strings.HasPrefix(s+"/", path+"/") || strings.HasPrefix(path+"/", s+"/")) {
					return fmt.Errorf("shared plugin directory")
				}
			}
		}
		if o.dry {
			return nil
		}
		m["plugins"] = append(entries[:i], entries[i+1:]...)
		if err := save(r, o.market(), m, false); err != nil {
			return err
		}
		if o.del {
			if err := r.RemoveAll(path); err != nil {
				return fmt.Errorf("unregistered but deletion failed: %w", err)
			}
		}
		return nil
	}
	return fmt.Errorf("plugin %q is not registered", name)
}

func (o *options) entry(r *os.Root, path string) (object, error) {
	if o.source != "local" {
		return o.remoteEntry(path)
	}
	if o.name != "" || o.description != "" || len(o.fields()) != 0 {
		return nil, errors.New("local plugins use manifest metadata, select --source for remote options")
	}
	abs, err := filepath.Abs(path)
	if err != nil {
		return nil, err
	}
	cwd, err := os.Getwd()
	if err != nil {
		return nil, err
	}
	rel, err := filepath.Rel(cwd, abs)
	if err != nil {
		return nil, err
	}
	if !filepath.IsLocal(rel) || rel == "." {
		return nil, fmt.Errorf("plugin must be inside the marketplace")
	}
	p, err := o.inspect(r, rel)
	if err != nil {
		return nil, err
	}
	entry := object{"name": p["name"], "source": "./" + filepath.ToSlash(rel)}
	if s := str(p, "description"); s != "" {
		entry["description"] = s
	}
	return entry, nil
}
