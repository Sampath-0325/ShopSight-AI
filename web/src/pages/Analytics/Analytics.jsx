import { useState, useEffect } from 'react';
import { PieChart, Pie, Cell, BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts';

const API_BASE = 'http://localhost:8000/api';

const COLORS = ['#6366f1', '#8b5cf6', '#ec4899', '#f43f5e', '#f59e0b', '#10b981'];

export const MarketSegmentsChart = () => {
  const [data, setData] = useState([]);

  useEffect(() => {
    fetch(`${API_BASE}/analytics/price-segments`)
      .then(res => res.json())
      .then(result => {
        const chartData = Object.keys(result).map(key => ({
          name: key,
          value: result[key]
        })).filter(item => item.value > 0);
        setData(chartData);
      })
      .catch(console.error);
  }, []);

  if (data.length === 0) return <div className="text-muted text-center py-8">Loading data...</div>;

  return (
    <ResponsiveContainer width="100%" height={300}>
      <PieChart>
        <Pie
          data={data}
          cx="50%"
          cy="50%"
          innerRadius={60}
          outerRadius={100}
          paddingAngle={5}
          dataKey="value"
        >
          {data.map((entry, index) => (
            <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
          ))}
        </Pie>
        <Tooltip 
          contentStyle={{ background: '#1e293b', border: '1px solid #334155', borderRadius: '8px' }}
          itemStyle={{ color: '#f8fafc' }}
        />
      </PieChart>
    </ResponsiveContainer>
  );
};

export const TopBrandsChart = () => {
  const [data, setData] = useState([]);

  useEffect(() => {
    fetch(`${API_BASE}/analytics/top-brands`)
      .then(res => res.json())
      .then(result => setData(result))
      .catch(console.error);
  }, []);

  if (data.length === 0) return <div className="text-muted text-center py-8">Loading data...</div>;

  return (
    <ResponsiveContainer width="100%" height={300}>
      <BarChart data={data} layout="vertical" margin={{ top: 5, right: 30, left: 40, bottom: 5 }}>
        <XAxis type="number" stroke="#94a3b8" fontSize={12} />
        <YAxis dataKey="brand" type="category" stroke="#94a3b8" fontSize={12} width={100} />
        <Tooltip 
          cursor={{fill: 'rgba(255,255,255,0.05)'}}
          contentStyle={{ background: '#1e293b', border: '1px solid #334155', borderRadius: '8px' }}
        />
        <Bar dataKey="products" fill="#8b5cf6" radius={[0, 4, 4, 0]} />
      </BarChart>
    </ResponsiveContainer>
  );
};

const Analytics = () => {
  return (
    <div className="page-container animate-fade-in">
      <header className="page-header">
        <h1 className="page-title">Advanced Analytics</h1>
        <p className="text-muted">Visualizing market trends and brand performance</p>
      </header>

      <div className="charts-grid" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(400px, 1fr))', gap: '2rem' }}>
        <div className="glass-panel" style={{ padding: '2rem' }}>
          <h3 className="mb-6">Market Segmentation (by Price)</h3>
          <MarketSegmentsChart />
        </div>
        
        <div className="glass-panel" style={{ padding: '2rem' }}>
          <h3 className="mb-6">Top Brands (Product Count)</h3>
          <TopBrandsChart />
        </div>
      </div>
    </div>
  );
};

export default Analytics;
