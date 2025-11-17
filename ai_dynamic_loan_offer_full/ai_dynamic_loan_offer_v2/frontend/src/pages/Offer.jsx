import { useParams } from 'react-router-dom'
import { useEffect, useState } from 'react'
import axios from 'axios'

export default function Offer(){
  const { id } = useParams()
  const [offer, setOffer] = useState(null)
  useEffect(()=>{
    axios.get('/api/v1/offer/'+id).then(r=>setOffer(r.data)).catch(e=>console.error(e))
  },[id])
  if(!offer) return <div>Loading or processing... refresh in a few seconds</div>
  return (
    <div>
      <h2>Offer for {id}</h2>
      <pre>{JSON.stringify(offer, null, 2)}</pre>
    </div>
  )
}
