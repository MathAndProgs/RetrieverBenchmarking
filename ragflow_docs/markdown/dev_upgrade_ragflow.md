# https://ragflow.io/docs/dev/upgrade_ragflow

  * [](/)
  * [Guides](/docs/dev/category/guides)
  * Upgrading

Version: DEV

On this page

# Upgrading

Upgrade RAGFlow to `nightly-slim`/`nightly` or the latest, published release.

NOTE

Upgrading RAGFlow in itself will _not_ remove your uploaded/historical data.
However, be aware that `docker compose -f docker/docker-compose.yml down -v`
will remove Docker container volumes, resulting in data loss.

## Upgrade RAGFlow to `nightly-slim`/`nightly`, the most recent, tested Docker
image​

`nightly-slim` refers to the RAGFlow Docker image _without_ embedding models,
while `nightly` refers to the RAGFlow Docker image with embedding models. For
details on their differences, see
[ragflow/docker/.env](https://github.com/infiniflow/ragflow/blob/main/docker/.env).

To upgrade RAGFlow, you must upgrade **both** your code **and** your Docker
image:

  1. Clone the repo
         
         git clone https://github.com/infiniflow/ragflow.git  
         

  2. Update **ragflow/docker/.env** :

  * nightly-slim
  * nightly

    
    
    RAGFLOW_IMAGE=infiniflow/ragflow:nightly-slim  
    
    
    
    RAGFLOW_IMAGE=infiniflow/ragflow:nightly  
    

  3. Update RAGFlow image and restart RAGFlow:
         
         docker compose -f docker/docker-compose.yml pull  
         docker compose -f docker/docker-compose.yml up -d  
         

## Upgrade RAGFlow to the most recent, officially published release​

To upgrade RAGFlow, you must upgrade **both** your code **and** your Docker
image:

  1. Clone the repo
         
         git clone https://github.com/infiniflow/ragflow.git  
         

  2. Switch to the latest, officially published release, e.g., `v0.21.0`:
         
         git checkout -f v0.21.0  
         

  3. Update **ragflow/docker/.env** :

  * slim
  * full

    
    
    RAGFLOW_IMAGE=infiniflow/ragflow:v0.21.0-slim  
    
    
    
    RAGFLOW_IMAGE=infiniflow/ragflow:v0.21.0  
    

  4. Update the RAGFlow image and restart RAGFlow:
         
         docker compose -f docker/docker-compose.yml pull  
         docker compose -f docker/docker-compose.yml up -d  
         

## Frequently asked questions​

### Do I need to back up my datasets before upgrading RAGFlow?​

No, you do not need to. Upgrading RAGFlow in itself will _not_ remove your
uploaded data or dataset settings. However, be aware that `docker compose -f
docker/docker-compose.yml down -v` will remove Docker container volumes,
resulting in data loss.

### Upgrade RAGFlow in an offline environment (without Internet access)​

  1. From an environment with Internet access, pull the required Docker image.
  2. Save the Docker image to a **.tar** file.
         
         docker save -o ragflow.v0.21.0.tar infiniflow/ragflow:v0.21.0  
         

  3. Copy the **.tar** file to the target server.
  4. Load the **.tar** file into Docker:
         
         docker load -i ragflow.v0.21.0.tar  
         

[Edit this
page](https://github.com/infiniflow/ragflow/tree/main/docs/guides/upgrade_ragflow.mdx)

[PreviousTracing](/docs/dev/tracing)[NextData Migration
Guide](/docs/dev/guides/migration/migrate_from_docker_compose)

  * Upgrade RAGFlow to `nightly-slim`/`nightly`, the most recent, tested Docker image
  * Upgrade RAGFlow to the most recent, officially published release
  * Frequently asked questions
    * Do I need to back up my datasets before upgrading RAGFlow?
    * Upgrade RAGFlow in an offline environment (without Internet access)

