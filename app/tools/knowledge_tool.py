from typing import List, Dict, Optional
import faiss
import numpy as np
from langchain.embeddings import HuggingFaceEmbeddings


class KnowledgeTool:
    """知识库管理工具"""
    
    def __init__(self):
        self.documents = []
        self.embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        self.index = None
    
    def add_document(self, content: str, metadata: Optional[Dict] = None) -> Dict:
        """添加文档到知识库"""
        doc_id = len(self.documents) + 1
        document = {
            "id": doc_id,
            "content": content,
            "metadata": metadata or {},
            "created_at": "2024-01-01T00:00:00"
        }
        self.documents.append(document)
        self._update_index()
        return document
    
    def search(self, query: str, top_k: int = 3) -> List[Dict]:
        """搜索知识库"""
        if not self.index:
            return []
        
        query_embedding = self.embeddings.embed_query(query)
        query_embedding = np.array([query_embedding], dtype=np.float32)
        
        distances, indices = self.index.search(query_embedding, top_k)
        
        results = []
        for i, idx in enumerate(indices[0]):
            if idx < len(self.documents):
                doc = self.documents[idx]
                results.append({
                    "document": doc,
                    "score": float(distances[0][i])
                })
        
        return results
    
    def get_document(self, doc_id: int) -> Optional[Dict]:
        """获取文档"""
        for doc in self.documents:
            if doc["id"] == doc_id:
                return doc
        return None
    
    def delete_document(self, doc_id: int) -> bool:
        """删除文档"""
        for i, doc in enumerate(self.documents):
            if doc["id"] == doc_id:
                self.documents.pop(i)
                self._update_index()
                return True
        return False
    
    def _update_index(self):
        """更新向量索引"""
        if not self.documents:
            self.index = None
            return
        
        embeddings = []
        for doc in self.documents:
            embedding = self.embeddings.embed_query(doc["content"])
            embeddings.append(embedding)
        
        embeddings = np.array(embeddings, dtype=np.float32)
        self.index = faiss.IndexFlatL2(embeddings.shape[1])
        self.index.add(embeddings)