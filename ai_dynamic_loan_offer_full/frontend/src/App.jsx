import { BrowserRouter, Routes, Route, Link } from 'react-router-dom'
import Onboard from './pages/Onboard'
import Upload from './pages/Upload'
import Offer from './pages/Offer'

export default function App(){
  return (
    <BrowserRouter>
      <div style={{padding:20}}>
        <h1>AI Loan Offer Demo</h1>
        <nav style={{marginBottom:10}}>
          <Link to='/'>Home</Link> | <Link to='/upload'>Upload</Link>
        </nav>
        <Routes>
          <Route path='/' element={<Onboard/>} />
          <Route path='/upload' element={<Upload/>} />
          <Route path='/offer/:id' element={<Offer/>} />
        </Routes>
      </div>
    </BrowserRouter>
  )
}
