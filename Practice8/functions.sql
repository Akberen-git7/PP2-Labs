-- 1. Іздеу функциясы
CREATE OR REPLACE FUNCTION get_contacts_by_pattern(p_pattern TEXT)
RETURNS TABLE(contact_name VARCHAR, contact_phone VARCHAR) AS $$
BEGIN
    RETURN QUERY 
    SELECT name, phone FROM contacts
    WHERE name ILIKE '%' || p_pattern || '%' 
       OR phone ILIKE '%' || p_pattern || '%';
END;
$$ LANGUAGE plpgsql;











-- 2. Пагинация функциясы
CREATE OR REPLACE FUNCTION get_contacts_paged(p_limit INT)
RETURNS TABLE(name VARCHAR, phone VARCHAR) AS $$
BEGIN
    RETURN QUERY 
    SELECT c.name, c.phone FROM contacts c
    ORDER BY c.name
    LIMIT p_limit OFFSET p_offset;
END;
$$ LANGUAGE plpgsql;


CREATE FUNCTION get_all_name(p_name text)
RETURNS int as 
DECLARE 
    cnt int;
BEGIN
    SELECT count(*) 
    insert into cnt
    FROM contacts WHERE name ILIKE '%' || p_name || '%'

    return cnt