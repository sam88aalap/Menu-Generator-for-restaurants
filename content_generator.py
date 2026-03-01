from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

import os

# Load API Key
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Use ChatOpenAI (recommended for gpt-4o-mini)
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7
)

# Step 1: Restaurant Name Prompt
prompt_template_name = PromptTemplate(
    input_variables=['cuisine'],
    template="""
Suggest exactly ONE fancy name for a {cuisine} restaurant.
Return ONLY the name.
Do NOT add quotes, explanations, or any extra text.
"""
)

# Step 2: Menu Items Prompt
prompt_template_items = PromptTemplate(
    input_variables=['restaurant_name'],
    template="Suggest 5 menu items for {restaurant_name}. Return them as a comma separated list."
)

# Parser for clean text
parser = StrOutputParser()

# Function to generate restaurant name + menu
def generate_restaurant_name_and_menu(cuisine: str):
    # Generate restaurant name
    restaurant_name = (prompt_template_name | llm | parser).invoke({"cuisine": cuisine}).strip()

    # Generate menu items
    menu = (prompt_template_items | llm | parser).invoke({"restaurant_name": restaurant_name}).strip()

    return {
        "restaurant_name": restaurant_name,
        "menu": menu
    }

# Test the function
if __name__ == "__main__":
    cuisine = input("Enter cuisine: ")
    response = generate_restaurant_name_and_menu(cuisine)

    print("\nRestaurant Name:")
    print(response["restaurant_name"].strip())

    print("\nMenu:")
    print(response["menu"])