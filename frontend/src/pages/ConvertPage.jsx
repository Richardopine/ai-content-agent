import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import './ConvertPage.css'

function ConvertPage() {
  const [text, setText] = useState('')
  const [selectedStyle, setSelectedStyle] = useState('')
  const [styles, setStyles] = useState([])
  const [convertedText, setConvertedText] = useState('')
  const [loading, setLoading] = useState(false)
  const [loadingStyles, setLoadingStyles] = useState(true)
  const [error, setError] = useState('')

  // 加载风格列表
  useEffect(() => {
    const fetchStyles = async () => {
      try {
        // 优先使用 /styles 接口，如果失败则使用 /projects
        let response = await fetch('/api/styles')
        if (!response.ok) {
          // 如果 /styles 不存在，尝试 /projects
          response = await fetch('/api/projects')
        }
        if (!response.ok) {
          throw new Error('获取风格列表失败')
        }
        const data = await response.json()
        // 支持两种响应格式：{styles: []} 或 {projects: []}
        const stylesList = data.styles || data.projects || []
        setStyles(stylesList)
        if (stylesList.length > 0) {
          setSelectedStyle(stylesList[0])
        }
      } catch (err) {
        setError('获取风格列表失败：' + err.message)
      } finally {
        setLoadingStyles(false)
      }
    }

    fetchStyles()
  }, [])

  const handleConvert = async () => {
    if (!text.trim()) {
      setError('请输入要转换的文本')
      return
    }

    if (!selectedStyle) {
      setError('请选择风格模板')
      return
    }

    setLoading(true)
    setError('')
    setConvertedText('')

    try {
      const response = await fetch(`/api/convert?style=${encodeURIComponent(selectedStyle)}`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text }),
      })

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({ detail: '转换失败' }))
        throw new Error(errorData.detail || '转换失败')
      }

      const data = await response.json()
      setConvertedText(data.converted_text || '')
    } catch (err) {
      setError(err.message || '转换失败，请检查网络连接')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="convert-page">
      <div className="page-container">
        <h1>文风转写</h1>
        <p className="page-description">
          输入待转换的文本，选择已保存的风格模板，系统将按照该风格进行转换。
        </p>

        <div className="form-section">
          <div className="form-group">
            <label htmlFor="style-select">选择风格模板：</label>
            {loadingStyles ? (
              <div className="loading-text">加载风格列表...</div>
            ) : styles.length === 0 ? (
              <div className="warning-text">
                暂无可用风格模板，请先<Link to="/extract-style">上传风格文件</Link>创建风格模板。
              </div>
            ) : (
              <select
                id="style-select"
                value={selectedStyle}
                onChange={(e) => setSelectedStyle(e.target.value)}
                className="large-select"
              >
                {styles.map((style) => (
                  <option key={style} value={style}>
                    {style}
                  </option>
                ))}
              </select>
            )}
          </div>

          <div className="form-group">
            <label htmlFor="input-text">待转换内容：</label>
            <textarea
              id="input-text"
              value={text}
              onChange={(e) => setText(e.target.value)}
              placeholder="请输入要转换的文本..."
              rows={10}
              className="large-textarea"
            />
          </div>

          <button
            onClick={handleConvert}
            disabled={loading || !selectedStyle || styles.length === 0}
            className="large-button"
          >
            {loading ? '转换中...' : '转换'}
          </button>

          {error && <div className="error-message">{error}</div>}

          {convertedText && (
            <div className="output-section">
              <label>转换结果：</label>
              <div className="output-text">{convertedText}</div>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default ConvertPage

