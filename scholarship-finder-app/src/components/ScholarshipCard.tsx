import '../styles/ScholarshipCard.css';

interface Scholarship {
  id: number;
  name: string;
  description: string;
  category: string;
  state: string;
  qualification: string;
  income: string;
  benefit: string;
  type: string;
  score?: number;
}

interface ScholarshipCardProps {
  scholarship: Scholarship;
  onClick: () => void;
}

function ScholarshipCard({ scholarship, onClick }: ScholarshipCardProps) {
  const truncate = (text: string, length: number) => {
    if (!text) return '';
    return text.length > length ? text.substring(0, length) + '...' : text;
  };

  return (
    <div className="scholarship-card" onClick={onClick}>
      <div className="card-header">
        <h3 className="card-title">{scholarship.name}</h3>
        {scholarship.score !== undefined && scholarship.score > 0 && (
          <span className="match-score">
            {(scholarship.score * 100).toFixed(0)}% match
          </span>
        )}
      </div>

      <p className="card-description">{truncate(scholarship.description, 150)}</p>

      <div className="card-tags">
        {scholarship.type && (
          <span className="tag tag-type">{scholarship.type}</span>
        )}
        {scholarship.category && (
          <span className="tag tag-category">{scholarship.category}</span>
        )}
        {scholarship.state && (
          <span className="tag tag-state">{scholarship.state}</span>
        )}
      </div>

      {scholarship.benefit && (
        <div className="card-benefit">
          <strong>Benefit:</strong> {truncate(scholarship.benefit, 100)}
        </div>
      )}

      <div className="card-footer">
        <button className="view-details-btn">View Details</button>
      </div>
    </div>
  );
}

export default ScholarshipCard;
