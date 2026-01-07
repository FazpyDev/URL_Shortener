
from Project import db

class Link(db.Model):
    __tablename__ = "Links"

    lid = db.Column(db.Integer, primary_key=True)
    ogLink = db.Column(db.String, nullable=False)
    newLink = db.Column(db.String, nullable=False)

    def get_id(self):
        return self.uid
    
