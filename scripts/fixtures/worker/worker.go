package worker

import "context"

// Run processes jobs synchronously until cancellation or channel closure.
func Run(ctx context.Context, jobs <-chan func()) {
	for job := range jobs {
		job()
	}
}
