import React, { useState, useEffect, useRef } from 'react';
import FoodProductCard from './FoodProductCard';
import FoodComparison from './FoodComparison';
import { 
  Search, 
  Scale, 
  Sparkles, 
  Filter, 
  Info, 
  X, 
  ArrowRight, 
  ShieldCheck, 
  AlertTriangle,
  RotateCcw
} from 'lucide-react';

const API_BASE = 'http://localhost:8000';

const CATEGORIES = [
  { id: 'all', label: 'All Products' },
  { id: 'biscuits', label: 'Biscuits & Cookies' },
  { id: 'chips_snacks', label: 'Chips & Namkeen' },
  { id: 'instant_noodles', label: 'Noodles & Ready Meals' },
  { id: 'beverages', label: 'Drinks & Juices' },
  { id: 'dairy', label: 'Milk & Dairy' },
  { id: 'breakfast_cereals', label: 'Cereals & Breakfast' },
];

export default function FoodCheckerPage() {
  const [query, setQuery] = useState('');
  const [autocompleteResults, setAutocompleteResults] = useState([]);
  const [selectedProduct, setSelectedProduct] = useState(null);
  const [allProducts, setAllProducts] = useState([]);
  const [loading, setLoading] = useState(false);
  const [activeCategory, setActiveCategory] = useState('all');
  const [showDropdown, setShowDropdown] = useState(false);

  // Compare mode state
  const [isCompareMode, setIsCompareMode] = useState(false);
  const [compareProductA, setCompareProductA] = useState(null);
  const [compareProductB, setCompareProductB] = useState(null);

  const searchContainerRef = useRef(null);

  // Initial load: fetch all products
  useEffect(() => {
    fetch(`${API_BASE}/api/food/search?limit=100`)
      .then((res) => (res.ok ? res.json() : null))
      .then((data) => {
        if (data && data.results) {
          setAllProducts(data.results);
          // Set default product (e.g. Maggi or Parle-G)
          const defaultItem = data.results.find((p) => p.name.includes('Maggi')) || data.results[0];
          setSelectedProduct(defaultItem);

          // Default comparison pair (e.g. Maggi vs Quaker Oats or Parle-G vs Marie Gold)
          const itemB = data.results.find((p) => p.name.includes('Quaker')) || data.results[1];
          setCompareProductA(defaultItem);
          setCompareProductB(itemB);
        }
      })
      .catch((err) => console.error('Error fetching foods:', err));
  }, []);

  // Autocomplete search handler
  useEffect(() => {
    if (!query.trim()) {
      setAutocompleteResults([]);
      return;
    }

    const timer = setTimeout(() => {
      setLoading(true);
      fetch(`${API_BASE}/api/food/search?q=${encodeURIComponent(query)}&limit=8`)
        .then((res) => (res.ok ? res.json() : null))
        .then((data) => {
          if (data && data.results) {
            setAutocompleteResults(data.results);
            setShowDropdown(true);
          }
        })
        .catch((err) => console.error('Autocomplete search error:', err))
        .finally(() => setLoading(false));
    }, 180);

    return () => clearTimeout(timer);
  }, [query]);

  // Click outside listener to dismiss autocomplete dropdown
  useEffect(() => {
    const handleClickOutside = (e) => {
      if (searchContainerRef.current && !searchContainerRef.current.contains(e.target)) {
        setShowDropdown(false);
      }
    };
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  const handleSelectProduct = (product) => {
    setSelectedProduct(product);
    setShowDropdown(false);
    setQuery('');

    // If in compare mode, update current slot
    if (isCompareMode) {
      if (!compareProductA) setCompareProductA(product);
      else if (!compareProductB) setCompareProductB(product);
      else setCompareProductA(product);
    }
  };

  const handleCompareClick = (product) => {
    setIsCompareMode(true);
    setCompareProductA(product);
    // Find an alternative product from same category or different category to compare
    const alternative = allProducts.find((p) => p.id !== product.id && p.category === product.category) 
                     || allProducts.find((p) => p.id !== product.id) 
                     || product;
    setCompareProductB(alternative);
  };

  // Filter products by category
  const filteredProducts = allProducts.filter((p) => {
    if (activeCategory === 'all') return true;
    return p.category === activeCategory;
  });

  return (
    <div className="space-y-6">
      
      {/* Top Banner & Mode Toggle */}
      <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-6 shadow-sm flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div className="space-y-1">
          <div className="flex items-center gap-2">
            <span className="px-2.5 py-0.5 text-xs font-bold uppercase tracking-wider rounded-full bg-emerald-500/15 text-emerald-400 border border-emerald-500/30">
              Indian Packaged Food Safety
            </span>
            <span className="text-xs text-slate-500 font-mono">100 Products Catalog</span>
          </div>
          <h2 className="text-2xl font-bold text-white tracking-tight">
            Food Safety & Nutri-Score Checker
          </h2>
          <p className="text-xs text-slate-400 max-w-xl leading-relaxed">
            Transparent, rule-based nutritional audit scoring packaged Indian foods on sugar, saturated fat, sodium, calories, and flagged chemical additives (E-numbers).
          </p>
        </div>

        {/* Compare Mode Toggle Button */}
        <div className="flex items-center gap-2 flex-shrink-0">
          <button
            onClick={() => setIsCompareMode(!isCompareMode)}
            className={`flex items-center gap-2 px-4 py-2.5 text-xs font-semibold rounded-xl border transition shadow-sm ${
              isCompareMode
                ? 'bg-blue-600 text-white border-blue-500 shadow-blue-500/20'
                : 'bg-slate-800 hover:bg-slate-700 text-slate-200 border-slate-700'
            }`}
          >
            <Scale className="w-4 h-4" />
            <span>{isCompareMode ? 'Compare Mode Active' : 'Compare Two Products'}</span>
          </button>
        </div>
      </div>

      {/* Autocomplete Search Bar */}
      <div ref={searchContainerRef} className="relative z-30">
        <div className="relative">
          <Search className="w-5 h-5 text-slate-400 absolute left-4 top-1/2 -translate-y-1/2 pointer-events-none" />
          <input
            type="text"
            value={query}
            onChange={(e) => {
              setQuery(e.target.value);
              setShowDropdown(true);
            }}
            onFocus={() => setShowDropdown(true)}
            placeholder="Search over 100 Indian products (e.g. 'Maggi', 'Lay\'s', 'Parle-G', 'Bournvita', 'Amul Milk')..."
            className="w-full bg-slate-900/90 border border-slate-700 hover:border-slate-600 focus:border-blue-500 rounded-xl pl-12 pr-10 py-3.5 text-sm text-slate-100 placeholder:text-slate-500 focus:outline-none focus:ring-2 focus:ring-blue-500/30 transition shadow-inner font-medium"
          />
          {query && (
            <button
              onClick={() => {
                setQuery('');
                setShowDropdown(false);
              }}
              className="absolute right-3.5 top-1/2 -translate-y-1/2 text-slate-400 hover:text-slate-200 p-1"
            >
              <X className="w-4 h-4" />
            </button>
          )}
        </div>

        {/* Autocomplete Dropdown */}
        {showDropdown && autocompleteResults.length > 0 && (
          <div className="absolute left-0 right-0 top-full mt-2 bg-slate-900 border border-slate-800 rounded-xl shadow-2xl overflow-hidden divide-y divide-slate-800/80 animate-in fade-in slide-in-from-top-2 duration-150">
            {autocompleteResults.map((item) => (
              <div
                key={item.id}
                onClick={() => handleSelectProduct(item)}
                className="p-3.5 hover:bg-slate-800/70 cursor-pointer flex items-center justify-between gap-4 transition"
              >
                <div className="space-y-0.5">
                  <div className="flex items-center gap-2">
                    <span className="text-[11px] font-mono text-slate-400 uppercase font-semibold">
                      {item.brand}
                    </span>
                    <span className="text-slate-600">&bull;</span>
                    <span className="text-[11px] text-slate-400 capitalize">
                      {item.category?.replace(/_/g, ' ')}
                    </span>
                    {item.estimated && (
                      <span className="text-[9px] uppercase px-1.5 py-0.2 rounded bg-blue-500/20 text-blue-400 font-bold">
                        Estimated
                      </span>
                    )}
                  </div>
                  <h4 className="text-sm font-semibold text-slate-100">{item.name}</h4>
                </div>

                <div className="flex items-center gap-3 flex-shrink-0">
                  <span className={`text-xs font-bold font-mono px-2 py-0.5 rounded ${
                    item.score >= 65 ? 'bg-emerald-500/20 text-emerald-400' :
                    item.score < 42 ? 'bg-rose-500/20 text-rose-400' :
                    'bg-amber-500/20 text-amber-400'
                  }`}>
                    {item.score} pts
                  </span>
                  <span className={`text-[10px] font-bold uppercase px-2 py-0.5 rounded border ${
                    item.verdict === 'Safe to eat' ? 'bg-emerald-500/15 text-emerald-300 border-emerald-500/30' :
                    item.verdict === 'Avoid / limit' ? 'bg-rose-500/15 text-rose-300 border-rose-500/30' :
                    'bg-amber-500/15 text-amber-300 border-amber-500/30'
                  }`}>
                    {item.verdict}
                  </span>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Category Pills Bar */}
      <div className="flex items-center gap-1.5 overflow-x-auto pb-1 scrollbar-none">
        {CATEGORIES.map((cat) => (
          <button
            key={cat.id}
            onClick={() => setActiveCategory(cat.id)}
            className={`px-3 py-1.5 text-xs font-medium rounded-lg whitespace-nowrap transition ${
              activeCategory === cat.id
                ? 'bg-slate-200 text-slate-950 font-bold shadow'
                : 'bg-slate-900/60 hover:bg-slate-800 text-slate-400 hover:text-slate-200 border border-slate-800'
            }`}
          >
            {cat.label}
          </button>
        ))}
      </div>

      {/* Main View: Compare Mode OR Single Product View */}
      {isCompareMode ? (
        <FoodComparison
          productA={compareProductA}
          productB={compareProductB}
          allProducts={allProducts}
          onSelectA={setCompareProductA}
          onSelectB={setCompareProductB}
          onClose={() => setIsCompareMode(false)}
        />
      ) : (
        <div className="space-y-6">
          {/* Main Selected Product Card */}
          {selectedProduct && (
            <div className="space-y-3">
              <div className="flex items-center justify-between">
                <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                  Inspecting Product Safety Audit:
                </span>
                <span className="text-xs text-slate-500">
                  Select any other product below to inspect
                </span>
              </div>
              <FoodProductCard
                product={selectedProduct}
                onSelectForCompare={handleCompareClick}
                isComparing={isCompareMode}
              />
            </div>
          )}

          {/* Quick-Pick Catalog Grid */}
          <div className="space-y-3 pt-4 border-t border-slate-800">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-slate-200">
                Browse Packaged Foods Catalog ({filteredProducts.length} items)
              </h3>
              <span className="text-xs text-slate-500">
                Click any product to view its complete audit
              </span>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3.5">
              {filteredProducts.slice(0, 18).map((prod) => (
                <div
                  key={prod.id}
                  onClick={() => setSelectedProduct(prod)}
                  className={`p-3.5 rounded-xl border cursor-pointer transition flex items-center justify-between gap-3 ${
                    selectedProduct?.id === prod.id
                      ? 'bg-blue-600/10 border-blue-500/50 shadow-md shadow-blue-500/5'
                      : 'bg-slate-900/50 hover:bg-slate-800/60 border-slate-800'
                  }`}
                >
                  <div className="space-y-1 min-w-0">
                    <div className="flex items-center gap-1.5 text-[10px] text-slate-400 font-mono">
                      <span className="uppercase font-semibold">{prod.brand}</span>
                      <span>&bull;</span>
                      <span className="capitalize">{prod.category?.replace(/_/g, ' ')}</span>
                      {prod.estimated && (
                        <span className="text-[9px] uppercase px-1 py-0.2 rounded bg-blue-500/20 text-blue-400">
                          Est.
                        </span>
                      )}
                    </div>
                    <h4 className="text-xs font-bold text-slate-100 truncate">{prod.name}</h4>
                  </div>

                  <div className="text-right flex-shrink-0">
                    <div className={`text-xs font-extrabold font-mono ${
                      prod.score >= 65 ? 'text-emerald-400' :
                      prod.score < 42 ? 'text-rose-400' :
                      'text-amber-400'
                    }`}>
                      {prod.score} <span className="text-[10px] text-slate-500 font-normal">pts</span>
                    </div>
                    <span className={`text-[9px] font-bold uppercase px-1.5 py-0.2 rounded inline-block mt-0.5 border ${
                      prod.verdict === 'Safe to eat' ? 'bg-emerald-500/15 text-emerald-300 border-emerald-500/30' :
                      prod.verdict === 'Avoid / limit' ? 'bg-rose-500/15 text-rose-300 border-rose-500/30' :
                      'bg-amber-500/15 text-amber-300 border-amber-500/30'
                    }`}>
                      {prod.verdict}
                    </span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* Persistent Disclaimer Footer */}
      <footer className="p-4 rounded-xl bg-slate-950 border border-slate-800/80 text-xs text-slate-500 flex flex-col sm:flex-row items-center justify-between gap-2">
        <span className="flex items-center gap-1.5 italic">
          <Info className="w-4 h-4 text-slate-500 flex-shrink-0" />
          General guidance, not medical advice.
        </span>
        <span className="text-[11px] text-slate-600">
          Scoring model inspired by Nutri-Score &amp; FSSAI packaged labelling criteria.
        </span>
      </footer>

    </div>
  );
}
