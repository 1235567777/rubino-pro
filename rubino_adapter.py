class RubinoAdapter:
    # Deliberately disabled until an authorized integration is verified.
    enabled = False

    async def publish_post(self, media_path: str, caption: str):
        raise RuntimeError("Rubino publishing is not connected to an authorized API.")

    async def list_comments(self):
        raise RuntimeError("Comment access is not connected.")

    async def reply_to_comment(self, comment_id: str, text: str):
        raise RuntimeError("Comment replies are not connected.")

    async def get_analytics(self):
        raise RuntimeError("Live analytics are not connected.")
