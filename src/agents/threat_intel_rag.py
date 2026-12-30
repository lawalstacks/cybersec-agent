# threat_intel_rag.py
#----------------------
# This script sets up a Retrieval-Augmented Generation (RAG) pipeline for Cyber Threat Intelligence
# using LangChain, ChromaDB, and HuggingFace embeddings. It loads documents from a text file,
# processes them, and allows querying via an LLM 
#----------------------

from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import Chroma
from langchain_openai import ChatOpenAI
from langchain_openai import OpenAIEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.documents import Document
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

from dotenv import load_dotenv
load_dotenv()


print("----Initializing Threat Intelligence RAG Pipeline----")

#
#step1: Load documents from a text file(DATA PREP)
#

print("\n[STEP 1] Loading documents from 'threat_intel.txt'...")

#load the raw text data from the file
loader = TextLoader("threat_intel.txt")

print(loader)
raw_text_data= loader.load()
print(raw_text_data)

#This file is loaded as a single documentm but we need to slit it into chunks for better processing.
#based on oour '---' seperator.

text_content = raw_text_data[0].page_content
print(f"Raw text content loaded: {text_content[:100]}...")  # Print first 100 characters for verification
all_splits = text_content.split('---')
print(f"Document split into {len(all_splits)} parts.")
print(all_splits)

#clean up any leading/railing whitespace from the splits

document_strings = [split.strip() for split in all_splits if split.strip()]

print(f"Cleaned document strings: {document_strings}")


