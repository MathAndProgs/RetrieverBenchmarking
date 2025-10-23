# https://ragflow.io/docs/dev/agent_introduction

  * [](/)
  * [Guides](/docs/dev/category/guides)
  * [Agents](/docs/dev/category/agents)
  * Introduction to agents

Version: DEV

On this page

# Introduction to agents

Key concepts, basic operations, a quick view of the agent editor.

* * *

DEPRECATED!

A new version is coming soon.

## Key concepts​

Agents and RAG are complementary techniques, each enhancing the other’s
capabilities in business applications. RAGFlow v0.8.0 introduces an agent
mechanism, featuring a no-code workflow editor on the front end and a
comprehensive graph-based task orchestration framework on the back end. This
mechanism is built on top of RAGFlow's existing RAG solutions and aims to
orchestrate search technologies such as query intent classification,
conversation leading, and query rewriting to:

  * Provide higher retrievals and,
  * Accommodate more complex scenarios.

## Create an agent​

NOTE

Before proceeding, ensure that:

  1. You have properly set the LLM to use. See the guides on [Configure your API key](/docs/dev/llm_api_key_setup) or [Deploy a local LLM](/docs/dev/deploy_local_llm) for more information.
  2. You have a dataset configured and the corresponding files properly parsed. See the guide on [Configure a dataset](/docs/dev/configure_knowledge_base) for more information.

Click the **Agent** tab in the middle top of the page to show the **Agent**
page. As shown in the screenshot below, the cards on this page represent the
created agents, which you can continue to edit.

![Agent_list](https://raw.githubusercontent.com/infiniflow/ragflow-
docs/main/images/agent_list.jpg)

We also provide templates catered to different business scenarios. You can
either generate your agent from one of our agent templates or create one from
scratch:

  1. Click **\+ Create agent** to show the **agent template** page:

![agent_template](https://raw.githubusercontent.com/infiniflow/ragflow-
docs/main/images/agent_template_list.jpg)

  2. To create an agent from scratch, click **Create Agent**. Alternatively, to create an agent from one of our templates, click the desired card, such as **Deep Research** , name your agent in the pop-up dialogue, and click **OK** to confirm.

_You are now taken to the**no-code workflow editor** page._

![add_component](https://raw.githubusercontent.com/infiniflow/ragflow-
docs/main/images/add_component.jpg)

  3. Click the **+** button on the **Begin** component to select the desired components in your workflow.

  4. Click **Save** to apply changes to your agent.

[Edit this
page](https://github.com/infiniflow/ragflow/tree/main/docs/guides/agent/agent_introduction.md)

[PreviousAgents](/docs/dev/category/agents)[NextEmbed agent into
webpage](/docs/dev/embed_agent_into_webpage)

  * Key concepts
  * Create an agent

