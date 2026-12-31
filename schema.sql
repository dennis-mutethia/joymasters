-- =====================================================
-- JOYMASTER'S CLEANING COMPANY
-- Database Schema
-- PostgreSQL / Supabase
-- =====================================================

CREATE TABLE IF NOT EXISTS bookings (
    id BIGSERIAL PRIMARY KEY,

    customer_name VARCHAR(150) NOT NULL,
    phone VARCHAR(30) NOT NULL,
    email VARCHAR(150),

    service VARCHAR(150) NOT NULL,
    property_type VARCHAR(100),

    preferred_date DATE,
    location TEXT NOT NULL,
    description TEXT,

    status VARCHAR(30) NOT NULL DEFAULT 'pending',

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT bookings_status_check
        CHECK (status IN (
            'pending',
            'confirmed',
            'in_progress',
            'completed',
            'cancelled'
        ))
);


-- =====================================================
-- ADMINISTRATORS
-- Passwords must be stored as secure password hashes.
-- =====================================================

CREATE TABLE IF NOT EXISTS admins (
    id BIGSERIAL PRIMARY KEY,

    username VARCHAR(100) NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,

    full_name VARCHAR(150),
    active BOOLEAN NOT NULL DEFAULT TRUE,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    last_login TIMESTAMPTZ
);


-- =====================================================
-- INDEXES
-- =====================================================

CREATE INDEX IF NOT EXISTS idx_bookings_status
    ON bookings(status);

CREATE INDEX IF NOT EXISTS idx_bookings_created_at
    ON bookings(created_at DESC);

CREATE INDEX IF NOT EXISTS idx_bookings_preferred_date
    ON bookings(preferred_date);


-- =====================================================
-- END
-- =====================================================