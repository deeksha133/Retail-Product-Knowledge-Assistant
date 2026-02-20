try:
    from langchain_core.prompts import PromptTemplate
    print('from langchain_core.prompts import PromptTemplate')
except Exception as e:
    print(f'core failed: {e}')

try:
    from langchain.prompts import PromptTemplate
    print('from langchain.prompts import PromptTemplate')
except Exception as e:
    print(f'langchain failed: {e}')

try:
    from langchain_classic.prompts import PromptTemplate
    print('from langchain_classic.prompts import PromptTemplate')
except Exception as e:
    print(f'classic failed: {e}')
