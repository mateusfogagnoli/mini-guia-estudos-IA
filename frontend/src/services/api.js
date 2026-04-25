import axios from 'axios'

const client = axios.create({
  baseURL: '/api',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// Handle errors globally
client.interceptors.response.use(
  response => response,
  error => {
    console.error('API Error:', error.message)
    throw error
  }
)

export const api = {
  getSources: (topicId) => 
    client.get('/sources/', { 
      params: topicId ? { topic_id: topicId } : {} 
    }).then(res => res.data),
  
  getSource: (id) => 
    client.get(`/sources/${id}/`).then(res => res.data),
  
  getTopics: () => 
    client.get('/topics/').then(res => res.data),
  
  getTopic: (id) => 
    client.get(`/topics/${id}/`).then(res => res.data),
  
  getAuthors: () => 
    client.get('/authors/').then(res => res.data),
  
  getAuthor: (id) => 
    client.get(`/authors/${id}/`).then(res => res.data),
}
