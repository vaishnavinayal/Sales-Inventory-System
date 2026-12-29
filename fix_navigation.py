# fix_navigation.py
import os

def fix_navigation():
    html_files = {
        'products.html': '/products',
        'sales.html': '/sales', 
        'reports.html': '/reports',
        'inventory.html': '/inventory'
    }
    
    for filename, active_page in html_files.items():
        filepath = os.path.join('frontend', filename)
        
        with open(filepath, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Replace navigation section
        new_nav = f'''<!-- Sidebar -->
        <div class="sidebar">
            <div class="sidebar-header">
                <h2>Sales & Inventory</h2>
            </div>
            <nav class="sidebar-nav">
                <a href="/dashboard" class="nav-item">
                    📊 Dashboard
                </a>
                <a href="/products" class="nav-item{" active" if active_page == "/products" else ""}">
                    📦 Products
                </a>
                <a href="/sales" class="nav-item{" active" if active_page == "/sales" else ""}">
                    💰 Sales
                </a>
                <a href="/inventory" class="nav-item{" active" if active_page == "/inventory" else ""}">
                    📋 Inventory
                </a>
                <a href="/reports" class="nav-item{" active" if active_page == "/reports" else ""}">
                    📈 Reports
                </a>
            </nav>
        </div>'''
        
        # Find and replace the sidebar section
        start_marker = '<!-- Sidebar -->'
        end_marker = '</div>\n\n        <!-- Main Content -->'
        
        start_idx = content.find(start_marker)
        end_idx = content.find(end_marker, start_idx)
        
        if start_idx != -1 and end_idx != -1:
            old_nav = content[start_idx:end_idx]
            content = content.replace(old_nav, new_nav)
            
            with open(filepath, 'w', encoding='utf-8') as file:
                file.write(content)
            
            print(f"✅ Fixed navigation in {filename}")
        else:
            print(f"❌ Could not find navigation section in {filename}")

if __name__ == '__main__':
    print("🔧 Fixing navigation across all HTML files...")
    fix_navigation()
    print("🎉 Navigation fixes completed!")