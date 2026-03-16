import PropTypes from "prop-types";

export default function FileUpload({ onUploadSuccess, isUploading }) {
  function handleFileChange(e) {
    const file = e.target.files?.[0];
    if (file) onUploadSuccess(file);
  }

  return (
    <div style={{
      border: "2px dashed #ccc",
      borderRadius: 12,
      padding: "48px 24px",
      textAlign: "center",
      cursor: "pointer",
    }}
      onClick={() => document.getElementById("file-input").click()}
    >
      <div style={{ fontSize: 40, marginBottom: 12 }}>📄</div>
      <div style={{ fontWeight: 600, marginBottom: 4 }}>
        {isUploading ? "Uploading and indexing..." : "Click to upload a PDF"}
      </div>
      <div style={{ fontSize: 13, color: "#888" }}>
        {isUploading ? "Please wait..." : "PDF files only"}
      </div>
      <input
        id="file-input"
        type="file"
        accept=".pdf"
        style={{ display: "none" }}
        onChange={handleFileChange}
      />
    </div>
  );
}

FileUpload.propTypes = {
  onUploadSuccess: PropTypes.func.isRequired,
  isUploading: PropTypes.bool.isRequired,
};