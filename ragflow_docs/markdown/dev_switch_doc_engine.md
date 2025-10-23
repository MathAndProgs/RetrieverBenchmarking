# https://ragflow.io/docs/dev/switch_doc_engine

  * [](/)
  * [Developers](/docs/dev/category/developers)
  * Switch document engine

Version: DEV

# Switch document engine

Switch your doc engine from Elasticsearch to Infinity.

* * *

RAGFlow uses Elasticsearch by default for storing full text and vectors. To
switch to [Infinity](https://github.com/infiniflow/infinity/), follow these
steps:

WARNING

Switching to Infinity on a Linux/arm64 machine is not yet officially
supported.

  1. Stop all running containers:
         
         $ docker compose -f docker/docker-compose.yml down -v  
         

WARNING

`-v` will delete the docker container volumes, and the existing data will be
cleared.

  2. Set `DOC_ENGINE` in **docker/.env** to `infinity`.

  3. Start the containers:
         
         $ docker compose -f docker-compose.yml up -d  
         

[Edit this
page](https://github.com/infiniflow/ragflow/tree/main/docs/develop/switch_doc_engine.md)

[PreviousLaunch service from
source](/docs/dev/launch_ragflow_from_source)[NextAcquire RAGFlow API
key](/docs/dev/acquire_ragflow_api_key)

