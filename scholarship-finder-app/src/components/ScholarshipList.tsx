import { useState } from 'react';
import ScholarshipCard from './ScholarshipCard';
import '../styles/ScholarshipList.css';

interface Scholarship {
  id: number;
  name: string;
  description: string;
  category: string;
  state: string;
  qualification: string;
  income: string;
  benefit: string;
  eligibility: string;
  applicationLink: string;
  type: string;
  provider: string;
  tags: string;
  score?: number;
}

interface ScholarshipListProps {
  scholarships: Scholarship[];
}

function ScholarshipList({ scholarships }: ScholarshipListProps) {
  const [selectedScholarship, setSelectedScholarship] = useState<Scholarship | null>(null);

  if (scholarships.length === 0) {
    return (
      <div className="empty-state">
        <h3>No scholarships found</h3>
        <p>Try adjusting your criteria and searching again.</p>
      </div>
    );
  }

  return (
    <>
      <div className="scholarship-list">
        <div className="list-header">
          <h2>{scholarships.length} Scholarships Found</h2>
          <p>Select a result to view full details.</p>
        </div>

        <div className="cards-grid">
          {scholarships.map((scholarship) => (
            <ScholarshipCard
              key={scholarship.id}
              scholarship={scholarship}
              onClick={() => setSelectedScholarship(scholarship)}
            />
          ))}
        </div>
      </div>

      {selectedScholarship && (
        <div className="modal-overlay" onClick={() => setSelectedScholarship(null)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <button
              className="modal-close"
              onClick={() => setSelectedScholarship(null)}
              aria-label="Close"
            >
              &#x2715;
            </button>

            <div className="modal-body">
              <h2>{selectedScholarship.name}</h2>

              <div className="modal-badges">
                {selectedScholarship.type && (
                  <span className="badge badge-type">{selectedScholarship.type}</span>
                )}
                {selectedScholarship.category && (
                  <span className="badge badge-category">{selectedScholarship.category}</span>
                )}
                {selectedScholarship.state && (
                  <span className="badge badge-state">{selectedScholarship.state}</span>
                )}
                {selectedScholarship.score !== undefined && selectedScholarship.score > 0 && (
                  <span className="badge badge-score">
                    Match: {(selectedScholarship.score * 100).toFixed(0)}%
                  </span>
                )}
              </div>

              <div className="modal-section">
                <h3>Description</h3>
                <p>{selectedScholarship.description || 'No description available.'}</p>
              </div>

              {selectedScholarship.benefit && (
                <div className="modal-section">
                  <h3>Benefits</h3>
                  <p>{selectedScholarship.benefit}</p>
                </div>
              )}

              {selectedScholarship.eligibility && (
                <div className="modal-section">
                  <h3>Eligibility</h3>
                  <p>{selectedScholarship.eligibility}</p>
                </div>
              )}

              {selectedScholarship.qualification && (
                <div className="modal-section">
                  <h3>Qualification Required</h3>
                  <p>{selectedScholarship.qualification}</p>
                </div>
              )}

              {selectedScholarship.income && (
                <div className="modal-section">
                  <h3>Income Criteria</h3>
                  <p>{selectedScholarship.income}</p>
                </div>
              )}

              {selectedScholarship.provider && (
                <div className="modal-section">
                  <h3>Provider</h3>
                  <p>{selectedScholarship.provider}</p>
                </div>
              )}

              {selectedScholarship.applicationLink && (
                <div className="modal-section">
                  <h3>Application</h3>
                  <a
                    href={selectedScholarship.applicationLink}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="application-link"
                  >
                    Apply on official site
                  </a>
                </div>
              )}
            </div>
          </div>
        </div>
      )}
    </>
  );
}

export default ScholarshipList;
