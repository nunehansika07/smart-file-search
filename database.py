{% extends "base.html" %}
{% block title %}Dashboard - Smart File Search{% endblock %}

{% block content %}
<div class="container py-5">
    
    <!-- Page Header -->
    <div class="page-header mb-4">
        <h1><i class="bi bi-grid text-primary"></i> File Dashboard</h1>
        <p class="text-muted">View, manage, and organize all your uploaded files</p>
    </div>
    
    <!-- ============================================================ -->
    <!-- CATEGORY FILTER BUTTONS                                      -->
    <!-- ============================================================ -->
    <div class="mb-4">
        <div class="d-flex flex-wrap gap-2 align-items-center">
            <span class="text-muted me-2"><i class="bi bi-funnel"></i> Filter:</span>
            
            <!-- All Files button -->
            <a href="/dashboard" class="btn btn-sm {% if current_filter == 'All' %}btn-primary{% else %}btn-outline-secondary{% endif %}">
                All Files <span class="badge bg-light text-dark ms-1">{{ files | length }}</span>
            </a>
            
            <!-- Category filter buttons -->
            {% for cat in categories %}
            <a href="/dashboard?category={{ cat['category'] }}" 
               class="btn btn-sm {% if current_filter == cat['category'] %}btn-primary{% else %}btn-outline-secondary{% endif %}">
                {{ cat['category'] }}
                {% if cat['category'] in category_counts %}
                <span class="badge bg-light text-dark ms-1">{{ category_counts[cat['category']] }}</span>
                {% endif %}
            </a>
            {% endfor %}
        </div>
    </div>
    
    <!-- ============================================================ -->
    <!-- FILES TABLE                                                   -->
    <!-- ============================================================ -->
    {% if files %}
    <div class="card-custom">
        <div class="d-flex justify-content-between align-items-center mb-3">
            <h5 class="mb-0">
                {% if current_filter == 'All' %}
                    All Files ({{ files | length }})
                {% else %}
                    {{ current_filter }} ({{ files | length }})
                {% endif %}
            </h5>
            <a href="/upload" class="btn btn-primary btn-sm">
                <i class="bi bi-plus-circle me-1"></i> Upload More
            </a>
        </div>
        
        <div class="table-responsive">
            <table class="table table-hover custom-table">
                <thead>
                    <tr>
                        <th>#</th>
                        <th>File Name</th>
                        <th>Category</th>
                        <th>Size</th>
                        <th>Upload Date</th>
                        <th>File Path</th>
                        <th>Actions</th>
                    </tr>
                </thead>
                <tbody>
                    {% for file in files %}
                    <tr id="file-row-{{ file.id }}">
                        <!-- Row number -->
                        <td class="text-muted">{{ loop.index }}</td>
                        
                        <!-- File name with icon -->
                        <td>
                            <div class="d-flex align-items-center gap-2">
                                <i class="bi bi-file-earmark-text text-primary"></i>
                                <span class="fw-medium">{{ file.filename }}</span>
                            </div>
                        </td>
                        
                        <!-- Category badge -->
                        <td>
                            <span class="badge-category badge-{{ file.category.lower().replace(' ', '-') }}">
                                {{ file.category }}
                            </span>
                        </td>
                        
                        <!-- File size -->
                        <td class="text-muted">{{ file.file_size }}</td>
                        
                        <!-- Upload date (only show date, not time) -->
                        <td class="text-muted">{{ file.upload_date[:10] }}</td>
                        
                        <!-- File path -->
                        <td>
                            <small class="text-muted font-mono">{{ file.filepath }}</small>
                        </td>
                        
                        <!-- Action buttons -->
                        <td>
                            <div class="d-flex gap-1">
                                <!-- Details button -->
                                <button class="btn btn-sm btn-outline-info" 
                                        onclick="showDetails({{ file.id }})"
                                        title="View Details">
                                    <i class="bi bi-eye"></i>
                                </button>
                                
                                <!-- Download button -->
                                <a href="/download/{{ file.id }}" 
                                   class="btn btn-sm btn-outline-success"
                                   title="Download">
                                    <i class="bi bi-download"></i>
                                </a>
                                
                                <!-- Delete button -->
                                <button class="btn btn-sm btn-outline-danger" 
                                        onclick="deleteFile({{ file.id }}, '{{ file.filename }}')"
                                        title="Delete">
                                    <i class="bi bi-trash"></i>
                                </button>
                            </div>
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
    
    {% else %}
    <!-- No files found -->
    <div class="text-center py-5">
        <div class="empty-state">
            <i class="bi bi-folder-x"></i>
            <h4>No files found</h4>
            {% if current_filter != 'All' %}
                <p class="text-muted">No {{ current_filter }} files uploaded yet</p>
                <a href="/dashboard" class="btn btn-outline-secondary me-2">View All Files</a>
            {% else %}
                <p class="text-muted">Start by uploading your first file</p>
            {% endif %}
            <a href="/upload" class="btn btn-primary">Upload Files</a>
        </div>
    </div>
    {% endif %}
</div>

<!-- ============================================================ -->
<!-- FILE DETAILS MODAL (Popup)                                   -->
<!-- ============================================================ -->
<div class="modal fade" id="fileDetailsModal" tabindex="-1">
    <div class="modal-dialog modal-lg">
        <div class="modal-content">
            <div class="modal-header">
                <h5 class="modal-title">
                    <i class="bi bi-file-earmark-text text-primary me-2"></i>
                    File Details
                </h5>
                <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
            </div>
            <div class="modal-body" id="modalContent">
                <div class="text-center">
                    <div class="spinner-border text-primary" role="status"></div>
                    <p>Loading...</p>
                </div>
            </div>
            <div class="modal-footer">
                <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
            </div>
        </div>
    </div>
</div>

{% endblock %}

{% block extra_js %}
<script src="{{ url_for('static', filename='js/dashboard.js') }}"></script>
{% endblock %}
