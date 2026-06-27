import { useState, useEffect } from 'react';
import './Home.css';
import { Package, Tags, Star, TrendingDown, Activity } from 'lucide-react';
import { MarketSegmentsChart, TopBrandsChart } from '../Analytics/Analytics';

const API_BASE = 'http://localhost:8000/api';

const KpiCard = ({ title, value, icon, color, loading }) => (
  <div className="kpi-card glass-panel interactive animate-fade-in">
    <div className="kpi-icon" style={{ backgroundColor: `${color}20`, color: color }}>
      {icon}
    </div>
    <div className="kpi-content">
      <h3 className="kpi-title">{title}</h3>
      <p className="kpi-value">{loading ? '...' : value}</p>
    </div>
  </div>
);

const Home = () => {
  const [kpis, setKpis] = useState({ products: 0, categories: 0, average_rating: 0, average_discount: 0 });
  const [marketHealth, setMarketHealth] = useState(0);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const kpiRes = await fetch(`${API_BASE}/analytics/executive-kpis`);
        if (kpiRes.ok) setKpis(await kpiRes.json());
        
        const healthRes = await fetch(`${API_BASE}/analytics/market-health`);
        if (healthRes.ok) {
          const healthData = await healthRes.json();
          setMarketHealth(healthData.market_health_index || 0);
        }
      } catch (error) {
        console.error('Error fetching data:', error);
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  return (
    <div className="home-container">
      <header className="page-header animate-fade-in">
        <h1 className="page-title">Executive Dashboard</h1>
        <p className="text-muted">Real-time product intelligence and market overview</p>
      </header>

      <div className="kpi-grid">
        <KpiCard title="Total Products" value={kpis.products} icon={<Package size={24} />} color="#6366f1" loading={loading} />
        <KpiCard title="Categories" value={kpis.categories} icon={<Tags size={24} />} color="#8b5cf6" loading={loading} />
        <KpiCard title="Avg Rating" value={kpis.average_rating ? kpis.average_rating.toFixed(1) : 0} icon={<Star size={24} />} color="#f59e0b" loading={loading} />
        <KpiCard title="Avg Discount" value={`${kpis.average_discount ? kpis.average_discount.toFixed(1) : 0}%`} icon={<TrendingDown size={24} />} color="#10b981" loading={loading} />
      </div>

      <div className="dashboard-content">
        <div className="health-section glass-panel animate-fade-in" style={{ animationDelay: '0.2s' }}>
          <div className="health-header">
            <Activity className="health-icon" />
            <h2>Market Health Index</h2>
          </div>
          <div className="progress-container">
            <div className="progress-bar-bg">
              <div 
                className="progress-bar-fill" 
                style={{ width: `${loading ? 0 : Math.min(marketHealth, 100)}%` }}
              ></div>
            </div>
            <div className="health-score text-gradient">{loading ? '...' : Math.min(marketHealth, 100)}/100</div>
          </div>
          <p className="text-muted mt-4">Calculated based on product availability, rating trends, and discount stability.</p>
        </div>

        <div className="charts-grid">
           <div className="glass-panel animate-fade-in" style={{ animationDelay: '0.3s', padding: '2rem' }}>
              <h3 className="mb-6">Market Segmentation</h3>
              <MarketSegmentsChart />
           </div>
           <div className="glass-panel animate-fade-in" style={{ animationDelay: '0.4s', padding: '2rem' }}>
              <h3 className="mb-6">Top Brands</h3>
              <TopBrandsChart />
           </div>
        </div>
      </div>
    </div>
  );
};

export default Home;
