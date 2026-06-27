import { useCallback, useEffect, useState } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { TrendingDown } from 'lucide-react';
import './Trends.css';

const API_BASE = 'http://localhost:8000/api';

const buildFallbackHistory = product => {
  if (!product) return [];

  const currentPrice = product.current_price || 0;
  const originalPrice = product.original_price || currentPrice;
  const midPrice = originalPrice && currentPrice
    ? originalPrice - ((originalPrice - currentPrice) / 2)
    : currentPrice;

  return [
    { date: 'Start', price: originalPrice },
    { date: 'Mid', price: Number(midPrice.toFixed(2)) },
    { date: 'Now', price: currentPrice },
  ];
};

const Trends = () => {
  const [drops, setDrops] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedProduct, setSelectedProduct] = useState(null);
  const [historyData, setHistoryData] = useState([]);

  const fetchHistory = useCallback(async product => {
    setSelectedProduct(product);

    try {
      const response = await fetch(`${API_BASE}/analytics/price-trend/${product.id}`);
      const data = await response.json();
      const dates = data.dates || [];
      const prices = data.prices || [];

      if (dates.length && prices.length) {
        setHistoryData(
          dates.map((date, index) => ({
            date,
            price: prices[index],
          }))
        );
      } else {
        setHistoryData(buildFallbackHistory(product));
      }
    } catch (error) {
      console.error(error);
      setHistoryData(buildFallbackHistory(product));
    }
  }, []);

  useEffect(() => {
    const fetchDrops = async () => {
      try {
        const response = await fetch(`${API_BASE}/analytics/top-price-drops`);
        const data = await response.json();
        setDrops(data);

        if (data.length > 0) {
          await fetchHistory(data[0]);
        }
      } catch (error) {
        console.error(error);
      } finally {
        setLoading(false);
      }
    };

    fetchDrops();
  }, [fetchHistory]);

  return (
    <div className="page-container animate-fade-in">
      <header className="page-header">
        <h1 className="page-title">Price Trends</h1>
        <p className="text-muted">Track historical pricing and market drops</p>
      </header>

      <div className="trends-grid">
        <div className="glass-panel drops-list">
          <h3 className="mb-4 flex items-center gap-2">
            <TrendingDown className="text-emerald-400" />
            Top Price Drops
          </h3>
          
          {loading ? (
            <div className="text-muted p-4">Loading drops...</div>
          ) : (
            <div className="drops-container">
              {drops.map(product => (
                <button
                  type="button"
                  key={`${product.id}-${product.history_id || 'discount'}`}
                  className={`drop-card ${selectedProduct?.id === product.id ? 'active' : ''}`}
                  onClick={() => fetchHistory(product)}
                >
                  <div className="drop-info">
                    <span className="drop-title" title={product.name}>{product.name}</span>
                    <span className="drop-brand">{product.brand || 'Unknown'}</span>
                  </div>
                  <div className="drop-prices">
                    <span className="drop-new">₹{product.current_price?.toFixed(2)}</span>
                    <span className="drop-old">₹{product.original_price?.toFixed(2)}</span>
                  </div>
                </button>
              ))}
              {drops.length === 0 && <div className="text-muted">No price drops detected yet.</div>}
            </div>
          )}
        </div>

        <div className="glass-panel chart-container">
          <h3 className="mb-4">Historical Pricing</h3>
          {selectedProduct ? (
            <>
              <p className="text-muted mb-6">Showing data for: <strong className="text-white">{selectedProduct.name}</strong></p>
              <ResponsiveContainer width="100%" height={400}>
                <LineChart data={historyData}>
                  <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
                  <XAxis dataKey="date" stroke="#94a3b8" />
                  <YAxis stroke="#94a3b8" domain={['dataMin - 10', 'dataMax + 10']} />
                  <Tooltip 
                    contentStyle={{ background: '#1e293b', border: '1px solid #334155', borderRadius: '8px' }}
                    itemStyle={{ color: '#10b981' }}
                  />
                  <Line type="monotone" dataKey="price" stroke="#10b981" strokeWidth={3} dot={{ r: 6, fill: '#1e293b', strokeWidth: 2 }} />
                </LineChart>
              </ResponsiveContainer>
            </>
          ) : (
            <div className="empty-chart text-muted">Select a product to view its price history.</div>
          )}
        </div>
      </div>
    </div>
  );
};

export default Trends;
