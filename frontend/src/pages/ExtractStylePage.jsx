import { useState } from 'react'
import './ExtractStylePage.css'

function ExtractStylePage() {
  const [projectName, setProjectName] = useState('')
  const [file, setFile] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0]
    if (selectedFile) {
      setFile(selectedFile)
      setError('')
      setSuccess('')
    }
  }

  const handleExtract = async () => {
    if (!projectName.trim()) {
      setError('请输入项目名称')
      return
    }

    if (!file) {
      setError('请选择要上传的文件')
      return
    }

    setLoading(true)
    setError('')
    setSuccess('')

    try {
      const formData = new FormData()
      formData.append('file', file)

      const response = await fetch(`/api/extract_style?project=${encodeURIComponent(projectName)}`, {
        method: 'POST',
        body: formData,
      })

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({ detail: '提取风格失败' }))
        throw new Error(errorData.detail || '提取风格失败')
      }

      const data = await response.json()
      setSuccess(`风格提取成功！项目 "${projectName}" 的风格已保存。`)
      setFile(null)
      setProjectName('')
      // 重置文件输入
      document.getElementById('file-input').value = ''
    } catch (err) {
      setError(err.message || '提取风格失败，请检查网络连接')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="extract-style-page">
      <div className="page-container">
        <h1>上传风格文件</h1>
        <p className="page-description">
          上传包含目标风格的文档或图片，系统将自动提取风格特征并保存。
          支持格式：DOCX、PDF、TXT、JPG、PNG、GIF、BMP
        </p>

        <div className="form-section">
          <div className="form-group">
            <label htmlFor="project-name">项目名称：</label>
            <input
              id="project-name"
              type="text"
              value={projectName}
              onChange={(e) => setProjectName(e.target.value)}
              placeholder="例如：niutanqin、academic_paper、novel"
              className="large-input"
            />
          </div>

          <div className="form-group">
            <label htmlFor="file-input">选择文件：</label>
            <input
              id="file-input"
              type="file"
              onChange={handleFileChange}
              accept=".docx,.pdf,.txt,.jpg,.jpeg,.png,.gif,.bmp"
              className="file-input"
            />
            {file && (
              <div className="file-info">
                已选择：{file.name} ({(file.size / 1024 / 1024).toFixed(2)} MB)
              </div>
            )}
          </div>

          <button
            onClick={handleExtract}
            disabled={loading}
            className="large-button"
          >
            {loading ? '提取中...' : '提取风格'}
          </button>

          {error && <div className="error-message">{error}</div>}
          {success && <div className="success-message">{success}</div>}
        </div>
      </div>
    </div>
  )
}

export default ExtractStylePage

