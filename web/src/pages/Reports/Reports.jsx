import { useState } from 'react';
import { Download, FileText, Table, FileSpreadsheet } from 'lucide-react';
import './Reports.css';

const API_BASE = 'http://localhost:8000/api';

const Reports = () => {
  const [downloading, setDownloading] = useState(null);

  const handleDownload = async (endpoint, type) => {
    setDownloading(type);
    try {
      const url = `${API_BASE}${endpoint}`;
      window.open(url, '_blank');
    } catch (error) {
      console.error('Error downloading report:', error);
    } finally {
      setTimeout(() => setDownloading(null), 1500); // Reset after 1.5s
    }
  };

  const reportCards = [
    {
      title: 'Executive PDF Report',
      description: 'Comprehensive PDF containing high-level KPIs, market health, and pricing charts.',
      icon: <FileText size={32} className="text-rose-400" />,
      endpoint: '/export/pdf/executive-report',
      type: 'pdf-exec',
      color: 'rose'
    },
    {
      title: 'Complete Excel Report',
      description: 'Full spreadsheet containing raw product data alongside analytics worksheets.',
      icon: <FileSpreadsheet size={32} className="text-emerald-400" />,
      endpoint: '/export/excel/executive-report',
      type: 'excel-exec',
      color: 'emerald'
    },
    {
      title: 'Raw Products (CSV)',
      description: 'Simple CSV dump of the entire product database for custom processing.',
      icon: <Table size={32} className="text-indigo-400" />,
      endpoint: '/export/csv/products',
      type: 'csv-prod',
      color: 'indigo'
    }
  ];

  return (
    <div className="page-container animate-fade-in">
      <header className="page-header">
        <h1 className="page-title">Export Reports</h1>
        <p className="text-muted">Generate and download comprehensive market data</p>
      </header>

      <div className="reports-grid">
        {reportCards.map((card) => (
          <div key={card.type} className={`glass-panel report-card hover-${card.color}`}>
            <div className="report-icon-wrapper">
              {card.icon}
            </div>
            <h3 className="report-title">{card.title}</h3>
            <p className="report-desc">{card.description}</p>
            
            <button 
              className={`download-btn btn-${card.color}`}
              onClick={() => handleDownload(card.endpoint, card.type)}
              disabled={downloading === card.type}
            >
              {downloading === card.type ? (
                'Generating...'
              ) : (
                <>
                  <Download size={18} />
                  Download
                </>
              )}
            </button>
          </div>
        ))}
      </div>
    </div>
  );
};

export default Reports;
