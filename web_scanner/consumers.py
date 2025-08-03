import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from .lib.scanner import run_scan, stop_scan
import asyncio


class ScannerConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.accept()
        await self.send(text_data=json.dumps({
            'type': 'connected',
            'message': 'Connected to scanner'
        }))

    async def disconnect(self, close_code):
        # Stop any running scan when client disconnects
        stop_scan()
        pass

    async def receive(self, text_data):
        data = json.loads(text_data)
        message_type = data.get('type')

        if message_type == 'start_scan':
            mode = data.get('mode', 'dummy')
            await self.start_scan(mode)
        elif message_type == 'stop_scan':
            await self.stop_scan()

    async def start_scan(self, mode):
        """Start scanning in the specified mode"""
        await self.send(text_data=json.dumps({
            'type': 'scanning_started',
            'message': f'Scan started in {mode} mode'
        }))

        if mode == 'automatic':
            # For automatic mode, we need to handle the background thread
            def emit_callback(stock_data):
                asyncio.create_task(self.send(text_data=json.dumps({
                    'type': 'stock_data',
                    'data': stock_data
                })))

            result = run_scan(mode='automatic', emit_callback=emit_callback)
            
            # Check if out of market hours
            if result is not None and hasattr(result, '__iter__'):
                for msg in result:
                    await self.send(text_data=json.dumps({
                        'type': 'info',
                        'data': msg
                    }))
        else:
            # For dummy and live modes, scan synchronously
            for stock_data in run_scan(mode=mode):
                await self.send(text_data=json.dumps({
                    'type': 'stock_data',
                    'data': stock_data
                }))
                
                if mode == 'live':
                    await asyncio.sleep(1)

    async def stop_scan(self):
        """Stop the current scan"""
        stop_scan()
        await self.send(text_data=json.dumps({
            'type': 'scan_stopped',
            'message': 'Scan stopped by user'
        })) 