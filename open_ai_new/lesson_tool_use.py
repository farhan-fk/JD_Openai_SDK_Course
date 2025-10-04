# According to OpenAI, the following tool types are supported directly in the Responses API:
# web_search_preview
# web_search_preview_2025_03_11
# file_search
# code_interpreter
# image_generation
# mcp (Model Context Protocol)
# computer_use_preview
# function (for defining your own API/tools)

from openai import OpenAI
import os
import base64
from dotenv import load_dotenv
from pathlib import Path
load_dotenv()




client = OpenAI()

response = client.responses.create(
    model="gpt-5-nano",
    tools=[{"type": "web_search"}],
    input="What was breaking news story from India Yesterday?"
)

print(response.output_text)
# Below Codes work but Saving Image is an issue
# few of the Inbuilt tools
# response = client.responses.create(
#     model="gpt-5-nano",
#     tools=[
#         {"type": "web_search"},                                   # optional if you want fresh data
#         {"type": "code_interpreter", "container": {"type": "auto"}}
#     ],
#     input=("Fetch India's population growth data (cite sources). "
#            "Then use Python (matplotlib/pandas) to create and save a PNG chart "
#            "named chart.png. Return the file."),
# )



# # --- Inspect what actually came back
# print("\n=== OUTPUT ITEMS ===")
# for i, item in enumerate(response.output):
#     print(i, getattr(item, "type", None), getattr(item, "tool_name", None))

# # --- Try to grab any files produced by the code interpreter
# saved = []
# for item in response.output:
#     if getattr(item, "type", None) == "tool_output" and getattr(item, "tool_name", None) == "code_interpreter":
#         # Some SDK builds expose a 'files' list. If present, download each.
#         files = getattr(item, "files", []) if hasattr(item, "files") else []
#         for f in files:
#             file_id = f.get("id") or f.get("file_id")
#             if not file_id:
#                 continue
#             content = client.files.content(file_id)
#             local = "chart.png" if f.get("filename", "").endswith(".png") else f"{file_id}.bin"
#             with open(local, "wb") as out:
#                 out.write(content)
#             saved.append(local)

# # Fallback: if the tool printed a base64 image directly (rare for code_interpreter)
# import re
# for item in response.output:
#     if getattr(item, "type", None) == "tool_output" and getattr(item, "tool_name", None) == "code_interpreter":
#         text = getattr(item, "content", "") or ""
#         m = re.search(r"data:image/(png|jpeg);base64,([A-Za-z0-9+/=]+)", text)
#         if m:
#             ext = "png" if m.group(1) == "png" else "jpg"
#             with open(f"chart_fallback.{ext}", "wb") as f:
#                 f.write(base64.b64decode(m.group(2)))
#             saved.append(f"chart_fallback.{ext}")

# print("\nSaved files:", saved)
# print("\nFinal text:")
# print(response.output_text)




# # 1) Point to your local file (use absolute path to avoid cwd confusion)
# PDF_PATH = Path(r"C:\Users\ffarh\OneDrive\Desktop\LLM_Full_Content\open_ai_new\two-wheeler-Policy-wording.pdf")
# assert PDF_PATH.exists(), f"File not found: {PDF_PATH}"



# # Step 2. Use that file with file_search
# # Not working as of now will explore vector id as per official documentation

# print("Creating vector store …")
# vs = client.beta.vector_stores.create(name="my_policies_store")
# VECTOR_STORE_ID = vs.id
# print("Vector store ID:", VECTOR_STORE_ID)

# print("Uploading & indexing file … (this may take a moment)")
# with PDF_PATH.open("rb") as f:
#     client.beta.vector_stores.file_batches.upload_and_poll(
#         vector_store_id=VECTOR_STORE_ID,
#         files=[f],
#     )
# print("File indexed in vector store.")

# QUESTION = "List key claim exclusions from this policy and cite clause numbers if present."

# response = client.responses.create(
#     model="gpt-5-nano",  # or gpt-4.1 etc.
#     input=QUESTION,
#     tools=[{
#         "type": "file_search",
#         "vector_store_ids": [VECTOR_STORE_ID]   # <-- restrict search to our store
#     }],
# )

# print("\n=== ANSWER ===")
# print(response.output_text)

# # ──────────────────────────────────────────────────────────────────────────────
# # OPTIONAL: show how to reuse the store on later runs without re-uploading
# # Just comment out steps 2–3 next time and set VECTOR_STORE_ID directly.
# # ────────────────────────────────────



