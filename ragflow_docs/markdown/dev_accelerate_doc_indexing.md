# https://ragflow.io/docs/dev/accelerate_doc_indexing

  * [](/)
  * [Guides](/docs/dev/category/guides)
  * [Datasets](/docs/dev/category/datasets)
  * [Best practices](/docs/dev/category/best-practices)
  * Accelerate indexing

Version: DEV

# Accelerate indexing

A checklist to speed up document parsing and indexing.

* * *

Please note that some of your settings may consume a significant amount of
time. If you often find that document parsing is time-consuming, here is a
checklist to consider:

  * Use GPU to reduce embedding time.
  * On the configuration page of your dataset, switch off **Use RAPTOR to enhance retrieval**.
  * Extracting knowledge graph (GraphRAG) is time-consuming.
  * Disable **Auto-keyword** and **Auto-question** on the configuration page of your dataset, as both depend on the LLM.
  * **v0.17.0+:** If all PDFs in your dataset are plain text and do not require GPU-intensive processes like OCR (Optical Character Recognition), TSR (Table Structure Recognition), or DLA (Document Layout Analysis), you can choose **Naive** over **DeepDoc** or other time-consuming large model options in the **Document parser** dropdown. This will substantially reduce document parsing time.

[Edit this
page](https://github.com/infiniflow/ragflow/tree/main/docs/guides/dataset/best_practices/accelerate_doc_indexing.mdx)

[PreviousBest practices](/docs/dev/category/best-
practices)[NextChat](/docs/dev/category/chat)

