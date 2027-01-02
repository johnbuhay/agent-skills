#!/bin/bash
#
# Count the lines of each file with a given extension in a directory.
# Replace this header and the functions with your own. Runs on bash 3.2.

set -euo pipefail

readonly DEFAULT_EXTENSION='sh'

err() {
  echo "[$(date +'%Y-%m-%dT%H:%M:%S%z')]: $*" >&2
}

usage() {
  cat <<END
Usage: ${0##*/} [-h] [-e extension] directory
  -e  file extension to count (default: ${DEFAULT_EXTENSION})
  -h  show this help
END
}

#######################################
# Print the line count of every matching file.
# Arguments:
#   Directory to search, not recursively.
#   File extension, without the dot.
# Outputs:
#   One "count path" line per file to stdout.
# Returns:
#   Non-zero if no file matches.
#######################################
count_lines() {
  local directory="$1"
  local extension="$2"
  local found='false'
  local file
  local count

  for file in "${directory}"/*."${extension}"; do
    [[ -f "${file}" ]] || continue
    count="$(wc -l <"${file}")"
    printf '%d %s\n' "${count}" "${file}"
    found='true'
  done

  [[ "${found}" == 'true' ]]
}

main() {
  local extension="${DEFAULT_EXTENSION}"
  local flag

  while getopts 'e:h' flag; do
    case "${flag}" in
      e) extension="${OPTARG}" ;;
      h)
        usage
        return 0
        ;;
      *)
        usage >&2
        return 2
        ;;
    esac
  done
  shift $(( OPTIND - 1 ))

  if (( $# != 1 )) || [[ ! -d "$1" ]]; then
    err 'Expected one existing directory'
    usage >&2
    return 2
  fi

  if ! count_lines "$1" "${extension}"; then
    err "No .${extension} files in $1"
    return 1
  fi
}

main "$@"
