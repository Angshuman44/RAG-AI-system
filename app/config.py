from functools import lru_cache  # concept of using cahche to instantly retrive env variables if nothing has changed, helps with latency
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config=SettingsConfigDict(env_file='.env',extra='ignore')
    aws_region:str='ap-southeast-2'
    aws_access_key_id:str=''
    aws_secret_access_key:str=''
    s3_bucket:str=''
    database_url:str=''  # Render PostgreSQL External Database URL
    bedrock_embed_model:str='amazon.titan-embed-text-v2:0'
    bedrock_chat_model:str='amazon.nova-lite-v1:0'
    embed_dim:int=1024
    max_upload_bytes:int=10485760
    pinecone_api_key:str=''
    pinecone_index_name:str='atlas-enterprise-ai-index'
    pinecone_cloud:str='aws'
    pinecone_region:str='ap-southeast-2'
    pinecone_ready_timeout:int=180
    min_relevance:float=0.25
    hitl_enabled:bool=True
    memory_turns:int=6
# all of these variables are instantce variable as they inherit the pydentic class and that i.e Base settings already uses __init__ in the backend and checks the variables, the kind of input it takes and initiates all these variabels

@lru_cache   #stores as lru cache memory and donot reinitiates the settings class
def settings() -> Settings: #Establishes an instance of setting class
    return Settings()