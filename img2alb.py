import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

load_dotenv()

class alb_data:
    artist: str = Field(description = "Name of the album's artist")
    album: str = Field(description = "Name of the album")
    release_year: str = Field(description = "Year album was released")
    genre: str = Field(description = "Genre of music album belongs to")