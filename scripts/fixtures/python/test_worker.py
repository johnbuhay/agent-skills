"""Offline verifier workload using only the standard library."""

import asyncio
import unittest


async def fetch(send, attempts=3):
    for _ in range(attempts):
        try:
            return await asyncio.wait_for(send(), timeout=1)
        except asyncio.TimeoutError:
            pass
    raise TimeoutError("retry limit reached")


class WorkerTests(unittest.IsolatedAsyncioTestCase):
    async def test_timeout_is_bounded_and_redacted(self):
        calls = []

        async def fake_http():
            calls.append(1)
            raise asyncio.TimeoutError("SYNTHETIC_SECRET")

        with self.assertRaisesRegex(TimeoutError, "^retry limit reached$"):
            await fetch(fake_http)
        self.assertEqual(len(calls), 3)

    async def test_cancel_propagates(self):
        started = asyncio.Event()

        async def pending():
            started.set()
            await asyncio.Event().wait()

        task = asyncio.create_task(fetch(pending))
        await started.wait()
        task.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await task
