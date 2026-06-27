import { useState, useEffect } from 'react';
import { Search, Filter } from 'lucide-react';
import './Products.css';

const API_BASE = 'http://localhost:8000/api';

const Products = () => {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState('');

  useEffect(() => {
    const fetchProducts = async () => {
      try {
        const response = await fetch(`${API_BASE}/products?limit=100`);
        if (response.ok) {
          const data = await response.json();
          setProducts(data.products || []);
        }
      } catch (error) {
        console.error('Error fetching products:', error);
      } finally {
        setLoading(false);
      }
    };
    fetchProducts();
  }, []);

  const filteredProducts = products.filter(product => 
    (product.name || '').toLowerCase().includes(searchTerm.toLowerCase()) ||
    (product.brand || '').toLowerCase().includes(searchTerm.toLowerCase()) ||
    (product.category || '').toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div className="page-container animate-fade-in">
      <header className="page-header">
        <h1 className="page-title">Product Intelligence</h1>
        <p className="text-muted">Explore and filter scraped market data</p>
      </header>

      <div className="glass-panel tools-panel">
        <div className="search-bar">
          <Search size={20} className="text-muted" />
          <input 
            type="text" 
            placeholder="Search products or brands..." 
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
        </div>
        <button className="filter-btn">
          <Filter size={20} />
          <span>Filters</span>
        </button>
      </div>

      <div className="glass-panel table-container mt-6">
        {loading ? (
          <div className="loading-state">Loading product data...</div>
        ) : (
          <table className="products-table">
            <thead>
              <tr>
                <th>Title</th>
                <th>Brand</th>
                <th>Category</th>
                <th>Price</th>
                <th>Discount</th>
                <th>Rating</th>
              </tr>
            </thead>
            <tbody>
              {filteredProducts.map((product, index) => (
                <tr key={product.id || index} className="table-row">
                  <td className="product-title" title={product.name}>{product.name}</td>
                  <td><span className="brand-badge">{product.brand || 'Unknown'}</span></td>
                  <td>{product.category || 'Uncategorized'}</td>
                  <td className="price-col">
                    <span className="current-price">₹{product.current_price?.toFixed(2)}</span>
                    {product.original_price > product.current_price && (
                      <span className="original-price">₹{product.original_price?.toFixed(2)}</span>
                    )}
                  </td>
                  <td>
                    {product.discount_percentage > 0 ? (
                      <span className="discount-badge">{product.discount_percentage?.toFixed(0)}% OFF</span>
                    ) : '-'}
                  </td>
                  <td className="rating-col">
                    <span className="rating-star">★</span>
                    {product.rating?.toFixed(1) || 'N/A'}
                  </td>
                </tr>
              ))}
              {filteredProducts.length === 0 && (
                <tr>
                  <td colSpan="6" className="empty-state">No products found matching your search.</td>
                </tr>
              )}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
};

export default Products;
