from elasticsearch import Elasticsearch

def get_client(host: str = "http://es:9200"):
    return Elasticsearch(hosts=[host])
