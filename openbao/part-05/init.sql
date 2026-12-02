-- Runs once, when the postgres container first starts. Test only, fake values only.
-- A database user just for OpenBao: it may create and drop users, but it is not a superuser.
-- OpenBao rotates this bootstrap password away in step 2, so it stops working after that.
CREATE ROLE openbao WITH LOGIN CREATEROLE PASSWORD 'EXAMPLE-bootstrap-test-only';

-- An example table for the app's logins to view.
CREATE TABLE orders (id serial PRIMARY KEY, item text NOT NULL);
INSERT INTO orders (item) VALUES ('example widget'), ('example gadget');

-- WITH GRANT OPTION lets OpenBao's user pass view-only access on to each new login.
-- Without it, the role's GRANT only warns, and the login gets permission denied.
GRANT SELECT ON ALL TABLES IN SCHEMA public TO openbao WITH GRANT OPTION;
