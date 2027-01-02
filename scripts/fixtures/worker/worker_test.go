package worker

import (
	"context"
	"testing"
	"time"
)

func TestWorker(t *testing.T) {
	for _, stop := range []string{"cancel", "close"} {
		t.Run(stop, func(t *testing.T) {
			ctx, cancel := context.WithCancel(context.Background())
			defer cancel()
			jobs := make(chan func())
			done := make(chan struct{})
			go func() {
				defer close(done)
				Run(ctx, jobs)
			}()
			deadline := time.After(2 * time.Second)
			for i := 0; i < 2; i++ {
				handled := make(chan struct{})
				select {
				case jobs <- func() { close(handled) }:
				case <-done:
					t.Fatal("returned before processing jobs")
				case <-deadline:
					t.Fatal("job blocked")
				}
				select {
				case <-handled:
				case <-deadline:
					t.Fatal("job was never executed")
				}
			}
			if stop == "close" {
				close(jobs)
			} else {
				cancel()
			}
			select {
			case <-done:
			case <-deadline:
				t.Fatalf("worker did not exit on %s", stop)
			}
		})
	}
}
