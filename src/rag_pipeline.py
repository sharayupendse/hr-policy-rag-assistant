from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.chat_models import ChatOllama

from langchain.chains.question_answering import load_qa_chain
from langchain.prompts import PromptTemplate

from src.prompts import PROMPT_TEMPLATE


# Load Hugging Face Embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load FAISS Vector Store
vector_store = FAISS.load_local(
    "vector_store",
    embeddings,
    allow_dangerous_deserialization=True
)

# Load Ollama Mistral Model
llm = ChatOllama(
    model="mistral",
    temperature=0
)

# Prompt Template
prompt = PromptTemplate(
    template=PROMPT_TEMPLATE,
    input_variables=["context", "question"]
)

# QA Chain
chain = load_qa_chain(
    llm,
    chain_type="stuff",
    prompt=prompt
)

# Response Function
def get_response(user_question):

    # Retrieve relevant documents
    docs = vector_store.similarity_search(
        user_question,
        k=3
    )

    # Generate answer
    response = chain.run(
        input_documents=docs,
        question=user_question
    )

    return response

    fromlangchain.memoryimportConversationBufferMemory
    memory=ConversationBufferMemory(memory_key="chat_history",return_messages=True)
 