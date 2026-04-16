# LangChain Structured Output Demo

This folder contains simple examples showing how to use **LangChain structured output** with:

- **Pydantic models**
- **TypedDict schemas**
- **JSON schema**

The examples use `ChatOpenAI` and demonstrate how to extract structured information from natural language product reviews.

## Files

- `pydantic_demo.py` – basic Pydantic example
- `typed_dict_demo.py` – basic TypedDict example
- `with_structured_output_pydantic.py` – structured output using a Pydantic schema
- `with_strctrd_output_typedDict.py` – structured output using a TypedDict schema
- `with_strctrd_output_json.py` – structured output using a JSON schema

## Requirements

Install the dependencies from [requirements.txt](requirements.txt):

```bash
pip install -r requirements.txt
```

## Environment Setup

Create a `.env` file in the project folder and add your OpenAI API key:

```env
OPENAI_API_KEY=your_api_key_here
```

## Run the Examples

You can run any script with Python:

```bash
python pydantic_demo.py
python typed_dict_demo.py
python with_structured_output_pydantic.py
python with_strctrd_output_typedDict.py
python with_strctrd_output_json.py
```

## What You Will Learn

- How to define response schemas
- How to force LLM output into structured formats
- How to use Pydantic, TypedDict, and JSON schema with LangChain

## Notes

- The examples use the model `gpt-4o-mini`.
- Make sure your API key is valid before running the scripts.

## Author

Amit Rastogi
