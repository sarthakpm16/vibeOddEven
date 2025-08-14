import os
import openai
from typing import List, Union
from dotenv import load_dotenv

load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")

def vibeoddeven(numbers: List[Union[int, float]]) -> List[str]:
    """
    Check if numbers are odd or even using OpenAI API.
    
    Args:
        numbers: List of numbers to check
        
    Returns:
        List of strings indicating 'Even' or 'Odd' for each number
    """
    if not openai.api_key:
        raise ValueError("OPENAI_API_KEY environment variable is not set")
    
    if not numbers:
        return []
    
    numbers_str = ", ".join(map(str, numbers))
    
    prompt = f"""Determine if each of these numbers is odd or even: {numbers_str}
    
    Return only a list of 'Even' or 'Odd' values, one for each number, separated by commas.
    Example: Even, Odd, Even, Odd"""
    
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that determines if numbers are odd or even."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=100,
            temperature=0
        )
        
        result = response.choices[0].message.content.strip()
        result_list = [item.strip() for item in result.split(",")]
        
        return result_list
        
    except Exception as e:
        raise Exception(f"Error calling OpenAI API: {str(e)}")
