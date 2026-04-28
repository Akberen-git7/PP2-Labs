-- 1. add_phone: Жаңа нөмір қосу
-- Контакт табылмаса хабарлама шығарады
CREATE OR REPLACE PROCEDURE add_phone(p_name VARCHAR, p_phone VARCHAR, p_type VARCHAR)
LANGUAGE plpgsql AS $$
DECLARE
    rows_affected INT;
BEGIN
    INSERT INTO phones (contact_id, phone, type)
    SELECT id, p_phone, p_type FROM contacts WHERE name = p_name;
    
    GET DIAGNOSTICS rows_affected = ROW_COUNT;
    IF rows_affected = 0 THEN
        RAISE NOTICE 'Ошибка: Контакт "%" не найден.', p_name;
    END IF;
END; $$;




-- 2. move_to_group: Топты ауыстыру (топ болмаса, жаңасын құрады)
CREATE OR REPLACE PROCEDURE move_to_group(p_name VARCHAR, p_group VARCHAR)
LANGUAGE plpgsql AS $$
DECLARE 
    g_id INT;
BEGIN
    INSERT INTO groups (name) VALUES (p_group) ON CONFLICT (name) DO NOTHING;
    SELECT id INTO g_id FROM groups WHERE name = p_group;
    
    UPDATE contacts SET group_id = g_id WHERE name = p_name;
    
    IF NOT FOUND THEN
        RAISE NOTICE 'Ошибка: Контакт "%" не найден.', p_name;
    END IF;
END; $$;





-- 3. search_contacts: Кеңейтілген іздеу (имя, email немесе телефон бойынша)
CREATE OR REPLACE FUNCTION search_contacts(p_query TEXT)
RETURNS TABLE(name VARCHAR, email VARCHAR, phone VARCHAR) AS $$
BEGIN
    RETURN QUERY
    SELECT c.name, c.email, p.phone
    FROM contacts c
    LEFT JOIN phones p ON c.id = p.contact_id
    WHERE c.name ILIKE '%' || p_query || '%'
       OR c.email ILIKE '%' || p_query || '%'
       OR p.phone ILIKE '%' || p_query || '%';
END;
$$ LANGUAGE plpgsql;