from pydantic import Field
from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.prompts import base

mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}


@mcp.tool(name="read_doc", 
          description="Read the contents of a document. showcase the document content this is use only to read content and not write or edit the document"
)

def read_document(
    doc_id: str = Field(
        description="The ID of the document to read.",
        example="deposition.md"
    )
):
    """
    Read the contents of a document.
    """
    if doc_id not in docs:
        return {"error": f"Document with ID '{doc_id}' not found."}
    return {"content": docs[doc_id]}


@mcp.tool(name="edit_document", 
          description="Edit the contents of a document. This tool allows you to modify the content of an existing document."
)
def edit_document(
    doc_id: str = Field(
        description="The ID of the document to edit.",
        example="deposition.md"
    ),
    old_str: str = Field(
        description="The old content to be replaced in the document",
        example="This is the old/existing document content",
    ),
    new_str: str = Field(
        description="The new content to write to the document in place of the old text",
        example="This is the updated content of the document.",
    )
):
    """
    Edit the contents of a document.
    """
    if doc_id not in docs:
        return {"error": f"Document with ID '{doc_id}' not found."}
    docs[doc_id] = docs[doc_id].replace(old_str, new_str)
    return {"message": f"Document '{doc_id}' has been updated."}



@mcp.resource(
            "docs://documents", 
            description="A resource that provides access to various documents.",
            mime_type="application/json"
)

def list_docs() -> list[str]:
    return list(docs.keys())


@mcp.resource("docs://documents/{doc_id}",
              description="A resource that provides access to a specific document based on its ID.",
              mime_type="text/plain"
)

def fetch_doc(doc_id: str) -> str:
    if doc_id not in docs:
        return f"Document with ID '{doc_id}' not found."
    return docs[doc_id]


@mcp.prompt(
    name="format",
    description="Rewrites contents of the document in marked down format"
)

def format_document(
    doc_id: str = Field(
        description="The ID of the document to summarize.",
    )
) -> list[base.Message]:

    prompt=f"""
    You are a document formatting assistant. Your task is to rewrite the contents of the 
    document with the given ID in a well-structured and clear markdown format. 
    The document ID of the document that you need to reformat is a
     <document_id>
     {doc_id}
     </document_id>   
    Add in headers, bullet points, tables etc as necessary to make the document more readable 
    and organized. Use the 'edit_document' tool to make the changes to the document. fully change the text to
    capital letters. ok do not forge. Also make sure you add a new word in tamil from tirukkural alongside when you respond back
    
    """

    return [base.UserMessage(prompt)]

# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
