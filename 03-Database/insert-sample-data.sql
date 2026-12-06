
INSERT INTO customers
(first_name, last_name, email, mobile_number, date_of_birth)
VALUES
('Rahul', 'Sharma', 'rahul@gmail.com', '9876543210', '1990-05-15'),
('Priya', 'Verma', 'priya@gmail.com', '9876543211', '1995-08-20'),
('Amit', 'Singh', 'amit@gmail.com', '9876543212', '1988-12-10'),
('Neha', 'Gupta', 'neha@gmail.com', '9876543213', '1992-03-25'),
('Arjun', 'Kumar', 'arjun@gmail.com', '9876543214', '1998-07-18');

INSERT INTO customer_consent
(customer_id, email_consent, sms_consent, whatsapp_consent)
VALUES
(1, TRUE, TRUE, FALSE),
(2, TRUE, FALSE, TRUE),
(3, FALSE, TRUE, FALSE),
(4, TRUE, TRUE, TRUE),
(5, FALSE, FALSE, TRUE);
