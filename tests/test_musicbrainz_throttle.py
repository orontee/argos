import asyncio
import os
import time
import unittest
from unittest.mock import AsyncMock, Mock, call

from aiohttp.client import ClientResponse

from argos.info import MusicBrainzThrottle

FAKE_URL_0 = (
    "https://musicbrainz.invalid/ws/2/release/00000000-0000-0000-0000-000000000000"
)
FAKE_URL_1 = (
    "https://musicbrainz.invalid/ws/2/release/11111111-1111-1111-1111-111111111111"
)
FAKE_URL_2 = (
    "https://musicbrainz.invalid/ws/2/release/22222222-2222-2222-2222-222222222222"
)
FAKE_URL_3 = (
    "https://musicbrainz.invalid/ws/2/release/33333333-3333-3333-3333-333333333333"
)


@unittest.skipUnless(
    os.environ.get("ARGOS_SLOW_TESTS"),
    "set ARGOS_SLOW_TESTS=1 to run tests that wait on real delays",
)
class TestMusicBrainzThrottle(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.client = AsyncMock()

    async def test_without_503_nor_cache(self):
        resp = Mock()
        resp.status = 200
        resp.from_cache = False
        self.client.get = AsyncMock(return_value=resp)
        m = MusicBrainzThrottle()
        request_start_1 = time.monotonic()

        await m.get(self.client, FAKE_URL_0)
        request_end_1 = time.monotonic()
        self.client.get.assert_awaited_with(FAKE_URL_0)
        self.assertNotEqual(m._last_network_request, 0.0)

        self.client.get.reset_mock()
        await m.get(self.client, FAKE_URL_1)
        request_end_2 = time.monotonic()
        self.client.get.assert_awaited_with(FAKE_URL_1)
        self.assertAlmostEqual(
            request_end_2 - request_end_1,
            1.0 + request_end_1 - request_start_1,
            places=2,
        )

        self.client.get.reset_mock()
        await m.get(self.client, FAKE_URL_2)
        request_end_3 = time.monotonic()
        self.client.get.assert_awaited_with(FAKE_URL_2)
        self.assertAlmostEqual(
            request_end_3 - request_end_2,
            1.0 + request_end_1 - request_start_1,
            places=2,
        )

        self.client.get.reset_mock()
        await m.get(self.client, FAKE_URL_3)
        request_end_4 = time.monotonic()
        self.client.get.assert_awaited_with(FAKE_URL_3)
        self.assertAlmostEqual(
            request_end_4 - request_end_3,
            1.0 + request_end_1 - request_start_1,
            places=2,
        )

    async def test_without_503_but_cache(self):
        resp = Mock()
        resp.status = 200
        resp.from_cache = True

        self.client.get.return_value = resp
        m = MusicBrainzThrottle()
        request_start_1 = time.monotonic()
        await m.get(self.client, FAKE_URL_0)
        request_end_1 = time.monotonic()
        self.client.get.assert_awaited_with(FAKE_URL_0)
        self.assertEqual(m._last_network_request, 0.0)

        self.client.get.reset_mock()
        await m.get(self.client, FAKE_URL_1)
        request_end_2 = time.monotonic()
        self.client.get.assert_awaited_with(FAKE_URL_1)
        self.assertAlmostEqual(
            request_end_2 - request_end_1, request_end_1 - request_start_1, places=2
        )

    async def test_with_503_no_cache(self):
        resp = Mock()
        resp.status = 503
        resp.from_cache = False
        self.client.get.return_value = resp
        m = MusicBrainzThrottle()

        request_start_1 = time.monotonic()
        await m.get(self.client, FAKE_URL_0)
        request_end_1 = time.monotonic()
        self.assertNotEqual(m._last_network_request, 0.0)
        self.assertGreaterEqual(request_end_1 - request_start_1, 1.0 + 2.0 + 4.0)
        self.assertEqual(
            self.client.get.mock_calls,
            [
                call(FAKE_URL_0),
                call().release(),
                call(FAKE_URL_0),
                call().release(),
                call(FAKE_URL_0),
                call().release(),
                call(FAKE_URL_0),
            ],
        )
