import json

from channels.generic.websocket import AsyncWebsocketConsumer


class StreamConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.channel_layer.group_add("stream", self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard("stream", self.channel_name)

    async def stream_frame(self, event):
        message = {
            "type": "frame",
            "data": event["frame"],
            "detections": event.get("detections", []),
            "safety_score": event.get("safety_score", 100),
        }
        if "alerts" in event:
            message["alerts"] = event["alerts"]
        if "stats" in event:
            message["stats"] = event["stats"]
        await self.send(text_data=json.dumps(message))
