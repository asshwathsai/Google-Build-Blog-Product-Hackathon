import { useState } from 'react'
import axios from 'axios'
export default function Upload(){
  const [file, setFile] = useState(null)
  const [appId, setAppId] = useState(null)
  async function handleSubmit(e){
    e.preventDefault()
    if(!file) return alert('choose file')
    const fd = new FormData()
    fd.append('file', file)
    const res = await axios.post('/api/v1/apply', fd)
    setAppId(res.data.app_id)
  }
  return (
    <div>
      <h2>Upload CSV</h2>
      <form onSubmit={handleSubmit}>
        <input type='file' accept='.csv' onChange={e=>setFile(e.target.files[0])} /><br/>
        <button type='submit'>Upload</button>
      </form>
      {appId && <div><p>Application id: {appId}</p><a href={'/offer/'+appId}>View Offer</a></div>}
    </div>
  )
}
