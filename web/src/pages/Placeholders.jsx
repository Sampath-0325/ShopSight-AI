const PlaceholderPage = ({ title }) => (
  <div className="animate-fade-in">
    <header className="page-header">
      <h1 className="page-title">{title}</h1>
      <p className="text-muted">This module is under construction.</p>
    </header>
    <div className="glass-panel" style={{ padding: '3rem', textAlign: 'center', marginTop: '2rem' }}>
      <h2 className="text-gradient">Coming Soon</h2>
      <p className="text-muted mt-4">We're bringing a professional experience to the {title} module.</p>
    </div>
  </div>
);

export const Products = () => <PlaceholderPage title="Product Intelligence" />;
export const Analytics = () => <PlaceholderPage title="Advanced Analytics" />;
export const Trends = () => <PlaceholderPage title="Price Trends" />;
export const Reports = () => <PlaceholderPage title="Export Reports" />;
