-- ====================================================
-- SwiftStride Running Co. Database Schema
-- Designed for PostgreSQL
-- Includes Roles & Permissions, Employees, Customers, Products,
-- Orders, Suppliers, Marketing, and Audit Tracking
-- ====================================================

-- Enable UUID extension for UUID generation
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- ====================================================
-- Table: permissions
-- Stores individual permissions used to control access
-- ====================================================
CREATE TABLE permissions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name TEXT UNIQUE NOT NULL,         -- e.g., view_orders, edit_inventory
    description TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

COMMENT ON TABLE permissions IS 'Individual permissions to assign to roles';
COMMENT ON COLUMN permissions.name IS 'Unique permission name';
COMMENT ON COLUMN permissions.description IS 'Description of permission purpose';

-- Forward declaration for circular dependency between roles and employees
CREATE TABLE employees (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    hashed_password TEXT NOT NULL,
    phone TEXT,
    role_id UUID, -- Will add FK constraint later
    hire_date DATE,
    salary NUMERIC(12,2),
    status TEXT CHECK (status IN ('active', 'terminated')) DEFAULT 'active',
    created_at TIMESTAMPTZ DEFAULT NOW(),
    created_by UUID REFERENCES employees(id) ON DELETE SET NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    updated_by UUID REFERENCES employees(id) ON DELETE SET NULL
);

-- ====================================================
-- Table: roles
-- Stores roles that group permissions together
-- ====================================================
CREATE TABLE roles (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    role_name TEXT UNIQUE NOT NULL,  -- e.g., Admin, Sales, InventoryManager
    description TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),
);

-- Add the foreign key constraint to employees now that roles table exists
ALTER TABLE employees ADD CONSTRAINT fk_employees_role_id FOREIGN KEY (role_id) REFERENCES roles(id) ON DELETE SET NULL;


COMMENT ON TABLE roles IS 'User roles grouping multiple permissions';
COMMENT ON COLUMN roles.role_name IS 'Unique name of the role';

-- ====================================================
-- Table: role_permissions
-- Many-to-many relation between roles and permissions
-- ====================================================
CREATE TABLE role_permissions (
    role_id UUID REFERENCES roles(id) ON DELETE CASCADE,
    permission_id UUID REFERENCES permissions(id) ON DELETE CASCADE,
    PRIMARY KEY (role_id, permission_id)
);

COMMENT ON TABLE role_permissions IS 'Mapping between roles and permissions';

-- ====================================================
-- Table: employees (Definition moved up to resolve circular dependency)
-- ====================================================
COMMENT ON TABLE employees IS 'Employees managing the system';
COMMENT ON COLUMN employees.status IS 'Employment status';

-- ====================================================
-- Table: customers
-- Customers of SwiftStride with purchase history & contact info
-- ====================================================
CREATE TABLE customers (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    phone TEXT,
    address JSONB,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    created_by UUID REFERENCES employees(id) ON DELETE SET NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    updated_by UUID REFERENCES employees(id) ON DELETE SET NULL
);

COMMENT ON TABLE customers IS 'Registered customers of the company';

-- ====================================================
-- Table: leads
-- Potential new clients captured from events, ads, referrals
-- ====================================================
CREATE TABLE leads (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    source TEXT,                     -- e.g., event, referral, ad
    name TEXT NOT NULL,
    email TEXT,
    phone TEXT,
    status TEXT CHECK (status IN ('new', 'contacted', 'converted', 'lost')) DEFAULT 'new',
    notes TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    created_by UUID REFERENCES employees(id) ON DELETE SET NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    updated_by UUID REFERENCES employees(id) ON DELETE SET NULL
);

COMMENT ON TABLE leads IS 'Potential customers not yet converted';
COMMENT ON COLUMN leads.status IS 'Current status of the lead';

-- ====================================================
-- Table: memberships
-- Manages customer memberships & subscriptions
-- ====================================================
CREATE TABLE memberships (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    customer_id UUID REFERENCES customers(id) ON DELETE CASCADE,
    membership_type TEXT NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    status TEXT CHECK (status IN ('active', 'expired', 'canceled')) DEFAULT 'active',
    perks JSONB,   -- JSON array or object of perks and benefits
    created_at TIMESTAMPTZ DEFAULT NOW(),
    created_by UUID REFERENCES employees(id) ON DELETE SET NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    updated_by UUID REFERENCES employees(id) ON DELETE SET NULL
);

COMMENT ON TABLE memberships IS 'Customer membership subscriptions and perks';

-- ====================================================
-- Table: events
-- Running events & training programs offered by the company
-- ====================================================
CREATE TABLE events (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name TEXT NOT NULL,
    description TEXT,
    location TEXT,
    start_date TIMESTAMPTZ NOT NULL,
    end_date TIMESTAMPTZ NOT NULL,
    max_attendees INTEGER,
    price NUMERIC(10,2) DEFAULT 0,
    image_url TEXT,                   -- MinIO URL or key for event image
    created_at TIMESTAMPTZ DEFAULT NOW(),
    created_by UUID REFERENCES employees(id) ON DELETE SET NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    updated_by UUID REFERENCES employees(id) ON DELETE SET NULL
);

COMMENT ON TABLE events IS 'Running events and training sessions';

-- ====================================================
-- Table: event_registrations
-- Tracks customer registrations for events
-- ====================================================
CREATE TABLE event_registrations (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    event_id UUID REFERENCES events(id) ON DELETE CASCADE,
    customer_id UUID REFERENCES customers(id) ON DELETE CASCADE,
    registration_date TIMESTAMPTZ DEFAULT NOW(),
    status TEXT CHECK (status IN ('registered', 'canceled', 'attended')) DEFAULT 'registered',
    ticket_number TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    created_by UUID REFERENCES employees(id) ON DELETE SET NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    updated_by UUID REFERENCES employees(id) ON DELETE SET NULL
);

COMMENT ON TABLE event_registrations IS 'Event registration records per customer';

-- ====================================================
-- Table: warehouses
-- Warehouses or storage locations for inventory
-- ====================================================
CREATE TABLE warehouses (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name TEXT NOT NULL,
    address TEXT,
    city TEXT,
    state TEXT,
    zip TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    created_by UUID REFERENCES employees(id) ON DELETE SET NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    updated_by UUID REFERENCES employees(id) ON DELETE SET NULL
);

COMMENT ON TABLE warehouses IS 'Inventory storage locations';

-- ====================================================
-- Table: products
-- Products sold by the company (shoes, apparel, accessories)
-- ====================================================
CREATE TABLE products (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name TEXT NOT NULL,
    category TEXT,
    sku TEXT UNIQUE NOT NULL,
    description TEXT,
    price NUMERIC(10,2) NOT NULL,
    image_url TEXT,                   -- MinIO URL/key for product image
    created_at TIMESTAMPTZ DEFAULT NOW(),
    created_by UUID REFERENCES employees(id) ON DELETE SET NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    updated_by UUID REFERENCES employees(id) ON DELETE SET NULL
);

COMMENT ON TABLE products IS 'Catalog of products sold';

-- ====================================================
-- Table: product_variants
-- Variations of a product (size, color, warehouse stock)
-- ====================================================
CREATE TABLE product_variants (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    product_id UUID REFERENCES products(id) ON DELETE CASCADE,
    size TEXT,
    color TEXT,
    stock_quantity INTEGER DEFAULT 0,
    warehouse_id UUID REFERENCES warehouses(id) ON DELETE SET NULL,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    created_by UUID REFERENCES employees(id) ON DELETE SET NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    updated_by UUID REFERENCES employees(id) ON DELETE SET NULL
);

COMMENT ON TABLE product_variants IS 'Different sizes, colors, stock by warehouse';

-- ====================================================
-- Table: orders
-- Customer orders with shipping and payment info
-- ====================================================
CREATE TABLE orders (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    customer_id UUID REFERENCES customers(id) ON DELETE SET NULL,
    order_date TIMESTAMPTZ DEFAULT NOW(),
    status TEXT CHECK (status IN ('pending', 'shipped', 'delivered', 'returned', 'canceled')) DEFAULT 'pending',
    total_amount NUMERIC(12,2),
    shipping_address JSONB,
    billing_address JSONB,
    payment_method TEXT,
    tracking_number TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    created_by UUID REFERENCES employees(id) ON DELETE SET NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    updated_by UUID REFERENCES employees(id) ON DELETE SET NULL
);

COMMENT ON TABLE orders IS 'Customer purchase orders';

-- ====================================================
-- Table: order_items
-- Individual products within an order
-- ====================================================
CREATE TABLE order_items (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    order_id UUID REFERENCES orders(id) ON DELETE CASCADE,
    product_variant_id UUID REFERENCES product_variants(id) ON DELETE SET NULL,
    quantity INTEGER NOT NULL,
    unit_price NUMERIC(10,2) NOT NULL,
    total_price NUMERIC(12,2) NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    created_by UUID REFERENCES employees(id) ON DELETE SET NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    updated_by UUID REFERENCES employees(id) ON DELETE SET NULL
);

COMMENT ON TABLE order_items IS 'Products purchased within an order';

-- ====================================================
-- Table: suppliers
-- Suppliers providing products to the company
-- ====================================================
CREATE TABLE suppliers (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name TEXT NOT NULL,
    contact_name TEXT,
    email TEXT,
    phone TEXT,
    address TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    created_by UUID REFERENCES employees(id) ON DELETE SET NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    updated_by UUID REFERENCES employees(id) ON DELETE SET NULL
);

COMMENT ON TABLE suppliers IS 'Suppliers of products';

-- ====================================================
-- Table: supplier_products
-- Which suppliers supply which products and at what cost
-- ====================================================
CREATE TABLE supplier_products (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    supplier_id UUID REFERENCES suppliers(id) ON DELETE CASCADE,
    product_id UUID REFERENCES products(id) ON DELETE CASCADE,
    cost_price NUMERIC(10,2) NOT NULL,
    lead_time_days INTEGER,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    created_by UUID REFERENCES employees(id) ON DELETE SET NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    updated_by UUID REFERENCES employees(id) ON DELETE SET NULL
);

COMMENT ON TABLE supplier_products IS 'Supplier product pricing and lead time';

-- ====================================================
-- Table: purchase_orders
-- Orders placed to suppliers for restocking inventory
-- ====================================================
CREATE TABLE purchase_orders (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    supplier_id UUID REFERENCES suppliers(id) ON DELETE SET NULL,
    order_date TIMESTAMPTZ DEFAULT NOW(),
    status TEXT CHECK (status IN ('pending', 'received', 'canceled')) DEFAULT 'pending',
    total_amount NUMERIC(12,2),
    created_at TIMESTAMPTZ DEFAULT NOW(),
    created_by UUID REFERENCES employees(id) ON DELETE SET NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    updated_by UUID REFERENCES employees(id) ON DELETE SET NULL
);

COMMENT ON TABLE purchase_orders IS 'Orders placed to suppliers for inventory';

-- ====================================================
-- Table: purchase_order_items
-- Individual products ordered in a purchase order
-- ====================================================
CREATE TABLE purchase_order_items (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    purchase_order_id UUID REFERENCES purchase_orders(id) ON DELETE CASCADE,
    product_variant_id UUID REFERENCES product_variants(id) ON DELETE SET NULL,
    quantity INTEGER NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL,
    total_cost NUMERIC(12,2) NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    created_by UUID REFERENCES employees(id) ON DELETE SET NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    updated_by UUID REFERENCES employees(id) ON DELETE SET NULL
);

COMMENT ON TABLE purchase_order_items IS 'Items within a purchase order';

-- ====================================================
-- Table: marketing_campaigns
-- Campaigns for promotions and advertisements
-- =================================omitted==================================
CREATE TABLE marketing_campaigns (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name TEXT NOT NULL,
    description TEXT,
    start_date TIMESTAMPTZ,
    end_date TIMESTAMPTZ,
    budget NUMERIC(12,2),
    created_at TIMESTAMPTZ DEFAULT NOW(),
    created_by UUID REFERENCES employees(id) ON DELETE SET NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    updated_by UUID REFERENCES employees(id) ON DELETE SET NULL
);

COMMENT ON TABLE marketing_campaigns IS 'Marketing and promotional campaigns';

-- ====================================================
-- Table: campaign_metrics
-- Tracks effectiveness of marketing campaigns
-- ====================================================
CREATE TABLE campaign_metrics (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    campaign_id UUID REFERENCES marketing_campaigns(id) ON DELETE CASCADE,
    metric_name TEXT NOT NULL,
    metric_value NUMERIC,
    recorded_at TIMESTAMPTZ DEFAULT NOW(),
    created_at TIMESTAMPTZ DEFAULT NOW(),
    created_by UUID REFERENCES employees(id) ON DELETE SET NULL
);

COMMENT ON TABLE campaign_metrics IS 'Metrics measuring campaign success';

-- ====================================================
-- Table: audit_log
-- Records actions performed in the system for auditing
-- ====================================================
CREATE TABLE audit_log (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    entity_type TEXT NOT NULL,           -- e.g., 'orders', 'products'
    entity_id UUID,
    action TEXT NOT NULL,                -- e.g., 'insert', 'update', 'delete'
    performed_by UUID REFERENCES employees(id) ON DELETE SET NULL,
    performed_at TIMESTAMPTZ DEFAULT NOW(),
    details JSONB                       -- Details about the change
);

COMMENT ON TABLE audit_log IS 'Audit trail of system changes';

-- ====================================================
-- Indexes for performance
-- ====================================================
CREATE INDEX idx_orders_customer_id ON orders(customer_id);
CREATE INDEX idx_order_items_order_id ON order_items(order_id);
CREATE INDEX idx_event_registrations_event_id ON event_registrations(event_id);
CREATE INDEX idx_event_registrations_customer_id ON event_registrations(customer_id);

-- ====================================================
-- Trigger function to update updated_at timestamp
-- ====================================================
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- ====================================================
-- Attach the trigger to tables with updated_at column
-- ====================================================
CREATE TRIGGER trg_update_updated_at_permissions
BEFORE UPDATE ON permissions FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER trg_update_updated_at_roles
BEFORE UPDATE ON roles FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER trg_update_updated_at_employees
BEFORE UPDATE ON employees FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER trg_update_updated_at_customers
BEFORE UPDATE ON customers FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER trg_update_updated_at_leads
BEFORE UPDATE ON leads FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER trg_update_updated_at_memberships
BEFORE UPDATE ON memberships FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER trg_update_updated_at_events
BEFORE UPDATE ON events FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER trg_update_updated_at_event_registrations
BEFORE UPDATE ON event_registrations FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER trg_update_updated_at_warehouses
BEFORE UPDATE ON warehouses FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER trg_update_updated_at_products
BEFORE UPDATE ON products FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER trg_update_updated_at_product_variants
BEFORE UPDATE ON product_variants FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER trg_update_updated_at_orders
BEFORE UPDATE ON orders FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER trg_update_updated_at_order_items
BEFORE UPDATE ON order_items FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER trg_update_updated_at_suppliers
BEFORE UPDATE ON suppliers FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER trg_update_updated_at_supplier_products
BEFORE UPDATE ON supplier_products FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER trg_update_updated_at_purchase_orders
BEFORE UPDATE ON purchase_orders FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER trg_update_updated_at_purchase_order_items
BEFORE UPDATE ON purchase_order_items FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER trg_update_updated_at_marketing_campaigns
BEFORE UPDATE ON marketing_campaigns FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();