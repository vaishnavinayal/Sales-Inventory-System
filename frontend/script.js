class SalesInventorySystem {
    constructor() {
        this.currentUser = null;
        this.apiBase = 'http://localhost:5000/api';
        this.init();
    }

    init() {
        this.checkAuth();
        this.bindEvents();
    }

    bindEvents() {
        // Login form
        document.getElementById('loginForm')?.addEventListener('submit', (e) => this.handleLogin(e));
        
        // Navigation
        document.querySelectorAll('.nav-item').forEach(item => {
            item.addEventListener('click', (e) => this.navigate(e));
        });

        // Logout
        document.getElementById('logoutBtn')?.addEventListener('click', () => this.handleLogout());

        // Modal handlers
        document.querySelectorAll('.close-modal').forEach(btn => {
            btn.addEventListener('click', () => this.closeModal());
        });

        // Product form
        document.getElementById('productForm')?.addEventListener('submit', (e) => this.handleProductSubmit(e));
        
        // Sale form
        document.getElementById('saleForm')?.addEventListener('submit', (e) => this.handleSaleSubmit(e));
        
        // Global event listeners for interactive elements
        this.bindGlobalEvents();
    }

    bindGlobalEvents() {
        // Close modals when clicking outside
        document.addEventListener('click', (e) => {
            if (e.target.classList.contains('form-modal')) {
                e.target.style.display = 'none';
            }
        });

        // Escape key to close modals
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape') {
                this.closeAllModals();
            }
        });
    }

    closeAllModals() {
        document.querySelectorAll('.form-modal').forEach(modal => {
            modal.style.display = 'none';
        });
    }

    async checkAuth() {
        // For demo purposes, we'll check if user is logged in
        // In real app, this would verify with backend
        const user = JSON.parse(localStorage.getItem('currentUser'));
        if (user) {
            this.currentUser = user;
            this.showApp();
            this.loadDashboard();
        } else {
            this.showLogin();
        }
    }

    async handleLogin(e) {
        e.preventDefault();
        const formData = new FormData(e.target);
        const credentials = {
            username: formData.get('username'),
            password: formData.get('password')
        };

        const loadingBtn = e.target.querySelector('button[type="submit"]');
        const originalText = loadingBtn.innerHTML;
        loadingBtn.innerHTML = '<div class="loading"></div> Logging in...';
        loadingBtn.disabled = true;

        try {
            // Simulate API call - replace with actual fetch
            await new Promise(resolve => setTimeout(resolve, 1000));
            
            // Mock authentication - in real app, verify with backend
            if (['admin', 'manager', 'staff', 'john', 'sarah'].includes(credentials.username)) {
                this.currentUser = {
                    username: credentials.username,
                    role: this.getUserRole(credentials.username)
                };
                
                localStorage.setItem('currentUser', JSON.stringify(this.currentUser));
                this.showApp();
                this.loadDashboard();
                this.showAlert('Login successful!', 'success');
            } else {
                throw new Error('Invalid credentials');
            }
        } catch (error) {
            this.showAlert(error.message, 'error');
        } finally {
            loadingBtn.innerHTML = originalText;
            loadingBtn.disabled = false;
        }
    }

    getUserRole(username) {
        const roles = {
            'admin': 'admin',
            'manager': 'manager', 
            'john': 'manager',
            'staff': 'staff',
            'sarah': 'staff'
        };
        return roles[username] || 'staff';
    }

    async handleLogout() {
        this.currentUser = null;
        localStorage.removeItem('currentUser');
        this.showLogin();
        this.showAlert('Logged out successfully', 'success');
    }

    showLogin() {
        document.getElementById('loginPage').style.display = 'flex';
        document.getElementById('appContainer').style.display = 'none';
    }

    showApp() {
        document.getElementById('loginPage').style.display = 'none';
        document.getElementById('appContainer').style.display = 'block';
        this.updateUserInfo();
    }

    updateUserInfo() {
        const userInfo = document.getElementById('userInfo');
        if (userInfo && this.currentUser) {
            userInfo.innerHTML = `
                <span>Welcome, <strong>${this.currentUser.username}</strong></span>
                <span class="badge badge-info">${this.currentUser.role}</span>
                <button class="btn btn-danger" id="logoutBtn">Logout</button>
            `;
            // Re-bind logout button
            document.getElementById('logoutBtn').addEventListener('click', () => this.handleLogout());
        }
    }

    navigate(e) {
        e.preventDefault();
        const target = e.currentTarget.getAttribute('data-target');
        
        // Update active nav item
        document.querySelectorAll('.nav-item').forEach(item => item.classList.remove('active'));
        e.currentTarget.classList.add('active');
        
        // Load the appropriate page
        this.loadPage(target);
    }

    async loadPage(page) {
        document.querySelectorAll('.page').forEach(p => p.style.display = 'none');
        document.getElementById(page + 'Page').style.display = 'block';
        
        switch(page) {
            case 'dashboard':
                await this.loadDashboard();
                break;
            case 'products':
                await this.loadProducts();
                break;
            case 'sales':
                await this.loadSales();
                break;
            case 'inventory':
                await this.loadInventory();
                break;
            case 'reports':
                await this.loadReports();
                break;
        }
    }

    async loadDashboard() {
        try {
            // Load stats
            const stats = await this.fetchData('/dashboard/stats');
            this.updateStats(stats);
            
            // Load sales trend
            const trend = await this.fetchData('/dashboard/sales-trend?days=30');
            this.renderSalesChart(trend);
            
            // Load top products
            const topProducts = await this.fetchData('/dashboard/top-products?limit=5');
            this.renderTopProductsChart(topProducts);
            
            // Load recent sales
            const sales = await this.fetchData('/sales');
            this.renderRecentSales(sales.slice(0, 10));
            
        } catch (error) {
            console.error('Error loading dashboard:', error);
        }
    }

    updateStats(stats) {
        document.getElementById('totalRevenue').textContent = `$${stats.total_revenue.toLocaleString()}`;
        document.getElementById('totalProducts').textContent = stats.total_products.toLocaleString();
        document.getElementById('lowStock').textContent = stats.low_stock.toLocaleString();
        document.getElementById('totalSales').textContent = stats.total_sales.toLocaleString();
    }

    renderSalesChart(trendData) {
        const ctx = document.getElementById('salesChart').getContext('2d');
        
        // Destroy existing chart if it exists
        if (this.salesChart) {
            this.salesChart.destroy();
        }
        
        this.salesChart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: trendData.dates,
                datasets: [{
                    label: 'Daily Revenue',
                    data: trendData.revenues,
                    borderColor: '#4361ee',
                    backgroundColor: 'rgba(67, 97, 238, 0.1)',
                    borderWidth: 2,
                    fill: true,
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        grid: {
                            color: 'rgba(0, 0, 0, 0.1)'
                        }
                    },
                    x: {
                        grid: {
                            display: false
                        }
                    }
                }
            }
        });
    }

    renderTopProductsChart(topProductsData) {
        const ctx = document.getElementById('topProductsChart').getContext('2d');
        
        if (this.topProductsChart) {
            this.topProductsChart.destroy();
        }
        
        this.topProductsChart = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: topProductsData.products,
                datasets: [{
                    label: 'Units Sold',
                    data: topProductsData.quantities,
                    backgroundColor: [
                        '#4361ee', '#7209b7', '#4cc9f0', '#f72585', '#f8961e'
                    ],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        grid: {
                            color: 'rgba(0, 0, 0, 0.1)'
                        }
                    },
                    x: {
                        grid: {
                            display: false
                        }
                    }
                }
            }
        });
    }

    renderRecentSales(sales) {
        const tbody = document.querySelector('#recentSalesTable tbody');
        tbody.innerHTML = sales.map(sale => `
            <tr>
                <td>${sale.sale_id}</td>
                <td>${sale.product_name}</td>
                <td>${sale.quantity}</td>
                <td>$${sale.unit_price}</td>
                <td>$${sale.total_amount}</td>
                <td>${new Date(sale.sale_date).toLocaleDateString()}</td>
                <td><span class="badge badge-info">${sale.payment_method}</span></td>
            </tr>
        `).join('');
    }

    async loadProducts() {
        try {
            const products = await this.fetchData('/products');
            this.renderProductsTable(products);
        } catch (error) {
            console.error('Error loading products:', error);
        }
    }

    renderProductsTable(products) {
        const tbody = document.querySelector('#productsTable tbody');
        tbody.innerHTML = products.map(product => `
            <tr>
                <td>${product.product_id}</td>
                <td>${product.name}</td>
                <td>${product.category}</td>
                <td>$${product.price}</td>
                <td>${product.quantity}</td>
                <td>${product.reorder_level}</td>
                <td>
                    ${product.quantity <= product.reorder_level ? 
                        '<span class="badge badge-warning">Low Stock</span>' : 
                        '<span class="badge badge-success">In Stock</span>'
                    }
                </td>
                <td>
                    <button class="btn btn-info btn-sm" onclick="app.editProduct(${product.product_id})">Edit</button>
                    ${this.currentUser.role === 'admin' ? 
                        `<button class="btn btn-danger btn-sm" onclick="app.deleteProduct(${product.product_id})">Delete</button>` : 
                        ''
                    }
                </td>
            </tr>
        `).join('');
    }

    async loadSales() {
        try {
            const sales = await this.fetchData('/sales');
            this.renderSalesTable(sales);
            
            // Load products and employees for form
            const products = await this.fetchData('/products');
            const employees = await this.fetchData('/employees');
            this.populateSaleForm(products, employees);
        } catch (error) {
            console.error('Error loading sales:', error);
        }
    }

    renderSalesTable(sales) {
        const tbody = document.querySelector('#salesTable tbody');
        tbody.innerHTML = sales.map(sale => `
            <tr>
                <td>${sale.sale_id}</td>
                <td>${sale.product_name}</td>
                <td>${sale.quantity}</td>
                <td>$${sale.unit_price}</td>
                <td>$${sale.total_amount}</td>
                <td>${new Date(sale.sale_date).toLocaleDateString()}</td>
                <td>${sale.employee_name}</td>
                <td>${sale.customer_name}</td>
                <td><span class="badge badge-info">${sale.payment_method}</span></td>
            </tr>
        `).join('');
    }

    populateSaleForm(products, employees) {
        const productSelect = document.getElementById('saleProduct');
        const employeeSelect = document.getElementById('saleEmployee');
        
        productSelect.innerHTML = products.map(product => 
            `<option value="${product.product_id}" data-price="${product.price}">${product.name} - $${product.price}</option>`
        ).join('');
        
        employeeSelect.innerHTML = employees.map(employee => 
            `<option value="${employee.employee_id}">${employee.name}</option>`
        ).join('');
        
        // Update price when product changes
        productSelect.addEventListener('change', (e) => {
            const selectedOption = e.target.options[e.target.selectedIndex];
            const price = selectedOption.getAttribute('data-price');
            document.getElementById('salePrice').value = price;
        });
    }

    async loadInventory() {
        try {
            const transactions = await this.fetchData('/inventory/transactions');
            this.renderInventoryTable(transactions);
            
            const products = await this.fetchData('/products');
            this.populateInventoryForm(products);
        } catch (error) {
            console.error('Error loading inventory:', error);
        }
    }

    renderInventoryTable(transactions) {
        const tbody = document.querySelector('#inventoryTable tbody');
        tbody.innerHTML = transactions.map(transaction => `
            <tr>
                <td>${transaction.transaction_id}</td>
                <td>${transaction.product_name}</td>
                <td>
                    <span class="badge ${
                        transaction.transaction_type === 'in' ? 'badge-success' : 
                        transaction.transaction_type === 'out' ? 'badge-danger' : 'badge-warning'
                    }">
                        ${transaction.transaction_type.toUpperCase()}
                    </span>
                </td>
                <td>${transaction.quantity_change > 0 ? '+' : ''}${transaction.quantity_change}</td>
                <td>${transaction.new_quantity}</td>
                <td>${transaction.reason}</td>
                <td>${new Date(transaction.transaction_date).toLocaleString()}</td>
            </tr>
        `).join('');
    }

    populateInventoryForm(products) {
        const productSelect = document.getElementById('inventoryProduct');
        productSelect.innerHTML = products.map(product => 
            `<option value="${product.product_id}">${product.name} (Current: ${product.quantity})</option>`
        ).join('');
    }

    async loadReports() {
        // Load report data
        const sales = await this.fetchData('/sales');
        const products = await this.fetchData('/products');
        
        this.renderSalesReport(sales);
        this.renderInventoryReport(products);
    }

    renderSalesReport(sales) {
        const monthlySales = this.calculateMonthlySales(sales);
        const tbody = document.querySelector('#salesReport tbody');
        
        tbody.innerHTML = Object.entries(monthlySales).map(([month, data]) => `
            <tr>
                <td>${month}</td>
                <td>${data.count}</td>
                <td>$${data.revenue.toLocaleString()}</td>
                <td>$${data.average.toLocaleString()}</td>
            </tr>
        `).join('');
    }

    renderInventoryReport(products) {
        const lowStockProducts = products.filter(p => p.quantity <= p.reorder_level);
        const tbody = document.querySelector('#inventoryReport tbody');
        
        tbody.innerHTML = lowStockProducts.map(product => `
            <tr>
                <td>${product.name}</td>
                <td>${product.category}</td>
                <td>${product.quantity}</td>
                <td>${product.reorder_level}</td>
                <td><span class="badge badge-warning">Needs Reorder</span></td>
            </tr>
        `).join('');
    }

    calculateMonthlySales(sales) {
        const monthly = {};
        
        sales.forEach(sale => {
            const date = new Date(sale.sale_date);
            const monthKey = `${date.getFullYear()}-${(date.getMonth() + 1).toString().padStart(2, '0')}`;
            
            if (!monthly[monthKey]) {
                monthly[monthKey] = { count: 0, revenue: 0 };
            }
            
            monthly[monthKey].count++;
            monthly[monthKey].revenue += parseFloat(sale.total_amount);
        });
        
        // Calculate averages
        Object.keys(monthly).forEach(month => {
            monthly[month].average = monthly[month].revenue / monthly[month].count;
        });
        
        return monthly;
    }

    // Form handlers
    openModal(modalId) {
        document.getElementById(modalId).style.display = 'flex';
    }

    closeModal() {
        document.querySelectorAll('.form-modal').forEach(modal => {
            modal.style.display = 'none';
        });
    }

    async handleProductSubmit(e) {
        e.preventDefault();
        const formData = new FormData(e.target);
        
        const productData = {
            name: formData.get('name'),
            category: formData.get('category'),
            description: formData.get('description'),
            price: parseFloat(formData.get('price')),
            cost_price: parseFloat(formData.get('cost_price')),
            quantity: parseInt(formData.get('quantity')),
            reorder_level: parseInt(formData.get('reorder_level')),
            sku: formData.get('sku')
        };

        try {
            // Simulate API call
            await new Promise(resolve => setTimeout(resolve, 1000));
            this.showAlert('Product saved successfully!', 'success');
            this.closeModal();
            e.target.reset();
            await this.loadProducts();
        } catch (error) {
            this.showAlert('Error saving product', 'error');
        }
    }

    async handleSaleSubmit(e) {
        e.preventDefault();
        const formData = new FormData(e.target);
        
        const saleData = {
            product_id: parseInt(formData.get('product_id')),
            quantity: parseInt(formData.get('quantity')),
            unit_price: parseFloat(formData.get('unit_price')),
            employee_id: parseInt(formData.get('employee_id')),
            customer_name: formData.get('customer_name'),
            payment_method: formData.get('payment_method')
        };

        try {
            // Simulate API call
            await new Promise(resolve => setTimeout(resolve, 1000));
            this.showAlert('Sale recorded successfully!', 'success');
            this.closeModal();
            e.target.reset();
            await this.loadSales();
            await this.loadDashboard(); // Refresh dashboard stats
        } catch (error) {
            this.showAlert('Error recording sale', 'error');
        }
    }

    async handleInventorySubmit(e) {
        e.preventDefault();
        const formData = new FormData(e.target);
        
        const inventoryData = {
            product_id: parseInt(formData.get('product_id')),
            quantity: parseInt(formData.get('quantity')),
            reason: formData.get('reason')
        };

        try {
            // Simulate API call
            await new Promise(resolve => setTimeout(resolve, 1000));
            this.showAlert('Inventory updated successfully!', 'success');
            this.closeModal();
            e.target.reset();
            await this.loadInventory();
        } catch (error) {
            this.showAlert('Error updating inventory', 'error');
        }
    }

    // Utility methods
    async fetchData(endpoint) {
        // Simulate API call - replace with actual fetch
        await new Promise(resolve => setTimeout(resolve, 500));
        
        // Mock data based on endpoint
        switch(endpoint) {
            case '/dashboard/stats':
                return {
                    total_revenue: 125430.50,
                    total_products: 50,
                    low_stock: 8,
                    total_sales: 200
                };
            case '/dashboard/sales-trend?days=30':
                return this.generateSalesTrend();
            case '/dashboard/top-products?limit=5':
                return this.generateTopProducts();
            case '/sales':
                return this.generateSalesData();
            case '/products':
                return this.generateProductsData();
            case '/employees':
                return this.generateEmployeesData();
            case '/inventory/transactions':
                return this.generateInventoryTransactions();
            default:
                return [];
        }
    }

    // Mock data generators
    generateSalesTrend() {
        const dates = [];
        const revenues = [];
        const baseDate = new Date();
        
        for (let i = 29; i >= 0; i--) {
            const date = new Date(baseDate);
            date.setDate(date.getDate() - i);
            dates.push(date.toISOString().split('T')[0]);
            revenues.push(Math.random() * 5000 + 1000);
        }
        
        return { dates, revenues };
    }

    generateTopProducts() {
        return {
            products: ['iPhone 14 Pro', 'MacBook Pro', 'Samsung Galaxy', 'iPad Air', 'Sony Headphones'],
            quantities: [45, 32, 28, 25, 22],
            revenues: [44999.55, 63996.68, 25199.72, 14999.75, 7699.78]
        };
    }

    generateProductsData() {
        const categories = ['Electronics', 'Clothing', 'Home & Kitchen', 'Books', 'Sports & Outdoors'];
        const products = [];
        
        for (let i = 1; i <= 50; i++) {
            const category = categories[Math.floor(Math.random() * categories.length)];
            products.push({
                product_id: i,
                name: `Product ${i}`,
                category: category,
                price: (Math.random() * 500 + 10).toFixed(2),
                quantity: Math.floor(Math.random() * 100),
                reorder_level: 10,
                sku: `SKU${i.toString().padStart(3, '0')}`
            });
        }
        
        return products;
    }

    generateSalesData() {
        const sales = [];
        const products = this.generateProductsData().slice(0, 10);
        
        for (let i = 1; i <= 200; i++) {
            const product = products[Math.floor(Math.random() * products.length)];
            const quantity = Math.floor(Math.random() * 3) + 1;
            const unitPrice = parseFloat(product.price);
            
            sales.push({
                sale_id: i,
                product_id: product.product_id,
                product_name: product.name,
                quantity: quantity,
                unit_price: unitPrice,
                total_amount: (quantity * unitPrice).toFixed(2),
                sale_date: new Date(Date.now() - Math.random() * 90 * 24 * 60 * 60 * 1000),
                employee_id: Math.floor(Math.random() * 5) + 1,
                employee_name: `Employee ${Math.floor(Math.random() * 5) + 1}`,
                customer_name: ['Walk-in', 'John Doe', 'Jane Smith'][Math.floor(Math.random() * 3)],
                payment_method: ['cash', 'card', 'digital'][Math.floor(Math.random() * 3)]
            });
        }
        
        return sales.sort((a, b) => new Date(b.sale_date) - new Date(a.sale_date));
    }

    generateEmployeesData() {
        return [
            { employee_id: 1, name: 'John Smith' },
            { employee_id: 2, name: 'Sarah Johnson' },
            { employee_id: 3, name: 'Mike Davis' },
            { employee_id: 4, name: 'Emily Wilson' },
            { employee_id: 5, name: 'David Brown' }
        ];
    }

    generateInventoryTransactions() {
        const transactions = [];
        const products = this.generateProductsData().slice(0, 20);
        
        for (let i = 1; i <= 50; i++) {
            const product = products[Math.floor(Math.random() * products.length)];
            const type = ['in', 'out', 'adjustment'][Math.floor(Math.random() * 3)];
            const change = type === 'in' ? Math.floor(Math.random() * 50) + 10 : 
                          type === 'out' ? -Math.floor(Math.random() * 20) - 1 : 
                          Math.floor(Math.random() * 40) - 20;
            
            transactions.push({
                transaction_id: i,
                product_id: product.product_id,
                product_name: product.name,
                transaction_type: type,
                quantity_change: change,
                new_quantity: Math.max(0, product.quantity + change),
                reason: ['Restock', 'Sale', 'Return', 'Adjustment', 'Damage'][Math.floor(Math.random() * 5)],
                transaction_date: new Date(Date.now() - Math.random() * 30 * 24 * 60 * 60 * 1000)
            });
        }
        
        return transactions.sort((a, b) => new Date(b.transaction_date) - new Date(a.transaction_date));
    }

    showAlert(message, type) {
        const alert = document.createElement('div');
        alert.className = `alert alert-${type}`;
        alert.textContent = message;
        
        document.querySelector('.main-content').insertBefore(alert, document.querySelector('.main-content').firstChild);
        
        setTimeout(() => {
            alert.remove();
        }, 5000);
    }

    // Product management methods
    editProduct(productId) {
        // Implementation for editing product
        this.openModal('productModal');
        this.showAlert('Edit functionality would be implemented here', 'info');
    }

    async deleteProduct(productId) {
        if (confirm('Are you sure you want to delete this product?')) {
            try {
                // Simulate API call
                await new Promise(resolve => setTimeout(resolve, 1000));
                this.showAlert('Product deleted successfully', 'success');
                await this.loadProducts();
            } catch (error) {
                this.showAlert('Error deleting product', 'error');
            }
        }
    }
}

// Initialize the application
const app = new SalesInventorySystem();

// Make app available globally for HTML onclick handlers
window.app = app;