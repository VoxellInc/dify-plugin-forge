# Privacy Policy

This plugin connects Dify to Forge, the embedding API operated by Voxell, Inc.

## What the plugin sends

- The text you embed (knowledge base chunks and retrieval queries) and the selected model name are
  sent to the Forge API at `https://api.voxell.ai/v1/embeddings`, or to the API Base URL you
  configure.
- Your Forge API key is sent in the `Authorization` header of each request.
- If Dify supplies a user identifier, it is sent as the `user` field of the request.

## What the plugin stores or logs

The plugin does not collect, store, or log any user data. It keeps no state between requests. Your
API key is stored by Dify in your workspace's provider credentials, not by the plugin.

## Third parties

The only external service the plugin calls is the Forge API. How Voxell handles data sent to Forge
is described in the Voxell privacy policy: https://voxell.ai/privacy

## Contact

support@voxell.ai
