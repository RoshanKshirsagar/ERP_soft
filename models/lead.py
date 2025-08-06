from database import db

class Lead(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), nullable=False, unique=True)
    source = db.Column(db.String(100))
    status = db.Column(db.String(50), default="New")
    score = db.Column(db.Float, default=0.0)

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "source": self.source,
            "status": self.status,
            "score": self.score
        }
