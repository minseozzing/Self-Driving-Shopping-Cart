from app.extensions import db

# Placeholder for RFID related models
class RfidTag(db.Model):
    __tablename__ = 'rfid_tags'
    rfid_id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    # Add fields
    
class ScanEvent(db.Model):
    __tablename__ = 'scan_events'
    event_id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    # Add fields
