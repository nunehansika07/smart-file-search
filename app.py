{% extends "base.html" %}
{% block title %}Smart File Search - Home{% endblock %}

{% block content %}

<!-- ============================================================ -->
<!-- HERO SECTION - Welcome Banner                                 -->
<!-- ============================================================ -->
<section class="hero-section">
    <div class="container">
        <div class="hero-content text-center">
            <div class="hero-icon-wrap">
                <i class="bi bi-search-heart hero-icon"></i>
            </div>
            <h1 class="hero-title">Smart File Search</h1>
            <p class="hero-subtitle">Upload files, scan contents automatically, and search everything with keywords</p>
            
            <!-- Quick Action Buttons -->
            <div class="d-flex gap-3 justify-content-center flex-wrap mt-4">
                <a href="/upload" class="btn btn-primary btn-lg px-4">
                    <i class="bi bi-cloud-upload me-2"></i>Upload Files
                </a>
                <a href="/search" class="btn btn-outline-light btn-lg px-4">
                    <i class="bi bi-search me-2"></i>Search Files
                </a>
            </div>
        </div>
    </div>
</section>

<!-- ============================================================ -->
<!-- STATS SECTION - Show file counts                             -->
<!-- ============================================================ -->
<section class="py-5">
    <div class="container">
        <div class="row g-4 text-center">
            
            <!-- Total Files Card -->
            <div class="col-md-4">
                <div class="stat-card">
                    <div class="stat-icon" style="background: linear-gradient(135deg, #667eea, #764ba2);">
                        <i class="bi bi-files"></i>
                    </div>
                    <h2 class="stat-number">{{ total_files }}</h2>
                    <p class="stat-label">Total Files</p>
                </div>
            </div>
            
            <!-- Categories Count Card -->
            <div class="col-md-4">
                <div class="stat-card">
                    <div class="stat-icon" style="background: linear-gradient(135deg, #f093fb, #f5576c);">
                        <i class="bi bi-folder2-open"></i>
                    </div>
                    <h2 class="stat-number">{{ categories | length }}</h2>
                    <p class="stat-label">Categories</p>
                </div>
            </div>
            
            <!-- Search Capability Card -->
            <div class="col-md-4">
                <div class="stat-card">
                    <div class="stat-icon" style="background: linear-gradient(135deg, #4facfe, #00f2fe);">
                        <i class="bi bi-lightning-charge"></i>
                    </div>
                    <h2 class="stat-number">AI</h2>
                    <p class="stat-label">Smart Search</p>
                </div>
            </div>
        </div>
    </div>
</section>

<!-- ============================================================ -->
<!-- HOW IT WORKS SECTION                                         -->
<!-- ============================================================ -->
<section class="py-5 bg-subtle">
    <div class="container">
        <h2 class="section-title text-center mb-5">How It Works</h2>
        
        <div class="row g-4">
            <!-- Step 1 -->
            <div class="col-md-4">
                <div class="feature-card">
                    <div class="feature-step">1</div>
                    <div class="feature-icon"><i class="bi bi-upload"></i></div>
                    <h4>Upload Files</h4>
                    <p>Upload PDF, DOCX, TXT, Images, PPTX, or XLSX files. Multiple files at once supported!</p>
                </div>
            </div>
            
            <!-- Step 2 -->
            <div class="col-md-4">
                <div class="feature-card">
                    <div class="feature-step">2</div>
                    <div class="feature-icon"><i class="bi bi-cpu"></i></div>
                    <h4>Auto Scanning</h4>
                    <p>The app automatically reads the content and categorizes each file intelligently.</p>
                </div>
            </div>
            
            <!-- Step 3 -->
            <div class="col-md-4">
                <div class="feature-card">
                    <div class="feature-step">3</div>
                    <div class="feature-icon"><i class="bi bi-search"></i></div>
                    <h4>Smart Search</h4>
                    <p>Search by any keyword and find matching files, even from text inside the files!</p>
                </div>
            </div>
        </div>
    </div>
</section>

<!-- ============================================================ -->
<!-- CATEGORY BREAKDOWN                                           -->
<!-- ============================================================ -->
{% if categories %}
<section class="py-5">
    <div class="container">
        <h2 class="section-title text-center mb-5">Files by Category</h2>
        <div class="row g-3 justify-content-center">
            {% for cat in categories %}
            <div class="col-6 col-md-3 col-lg-2">
                <a href="/dashboard?category={{ cat['category'] }}" class="category-pill">
                    <i class="bi bi-folder2"></i>
                    <span class="cat-name">{{ cat['category'] }}</span>
                    <span class="cat-badge">{{ cat['count'] }}</span>
                </a>
            </div>
            {% endfor %}
        </div>
    </div>
</section>
{% endif %}

<!-- ============================================================ -->
<!-- RECENT FILES                                                 -->
<!-- ============================================================ -->
{% if recent_files %}
<section class="py-5 bg-subtle">
    <div class="container">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <h2 class="section-title mb-0">Recently Uploaded</h2>
            <a href="/dashboard" class="btn btn-sm btn-outline-primary">View All</a>
        </div>
        
        <div class="table-responsive">
            <table class="table table-hover custom-table">
                <thead>
                    <tr>
                        <th>File Name</th>
                        <th>Category</th>
                        <th>Uploaded</th>
                        <th>Action</th>
                    </tr>
                </thead>
                <tbody>
                    {% for file in recent_files %}
                    <tr>
                        <td>
                            <i class="bi bi-file-earmark me-2 text-primary"></i>
                            {{ file['filename'] }}
                        </td>
                        <td>
                            <span class="badge-category">{{ file['category'] }}</span>
                        </td>
                        <td class="text-muted">{{ file['upload_date'][:10] }}</td>
                        <td>
                            <a href="/download/{{ file['id'] }}" class="btn btn-sm btn-outline-secondary">
                                <i class="bi bi-download"></i>
                            </a>
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</section>
{% else %}
<!-- Show this if no files uploaded yet -->
<section class="py-5">
    <div class="container text-center">
        <div class="empty-state">
            <i class="bi bi-folder-plus"></i>
            <h4>No files yet!</h4>
            <p class="text-muted">Start by uploading your first file</p>
            <a href="/upload" class="btn btn-primary">Upload Now</a>
        </div>
    </div>
</section>
{% endif %}

{% endblock %}

{% block extra_js %}
<script>
// Helper to avoid Jinja2 calling Python functions in template
// Category icons are handled in CSS/JS instead
</script>
{% endblock %}
