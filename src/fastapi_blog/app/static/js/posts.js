import { escapeHtml, formatDate } from "/static/js/utils.js?v=2";

// Create HTML for a single post (must match _post_card.html.j2 and _post_author.html.j2)
function createPostHTML(post) {
    const userUrl = `/users/${post.author.id}/posts`;
    const username = escapeHtml(post.author.username);
    return `
        <div class="col-12">
            <article class="card">
                <div class="card-body">
                    <div class="d-flex align-items-center mb-3">
                        <a href="${userUrl}" class="me-3">
                            <span class="avatar avatar-md rounded-circle"
                                  style="background-image: url('${escapeHtml(post.author.image_path)}')"
                                  role="img"
                                  aria-label="${username}'s profile picture"></span>
                        </a>
                        <div>
                            <a href="${userUrl}" class="fw-bold">${username}</a>
                            <div class="text-secondary">${formatDate(post.date_created)}</div>
                        </div>
                    </div>
                    <h2 class="card-title text-break mb-2"><a href="/posts/${post.id}">${escapeHtml(post.title)}</a></h2>
                    <p class="mb-0 text-break" style="white-space: pre-wrap">${escapeHtml(post.content)}</p>
                </div>
            </article>
        </div>
    `;
}

// Make the "Load more" button fetch the next page from apiUrl and add it to the list.
// The server already rendered the first page, which holds `limit` posts
export function setupLoadMore(apiUrl, limit) {
    const postsContainer = document.getElementById("postsContainer");
    const loadMoreBtn = document.getElementById("loadMoreBtn");
    // The button is only on the page when there are more posts
    if (!loadMoreBtn) return;

    let currentOffset = limit;

    loadMoreBtn.addEventListener("click", async () => {
        // Disable the button and show Tabler's spinner in place of the label
        loadMoreBtn.disabled = true;
        loadMoreBtn.classList.add("btn-loading");
        loadMoreBtn.setAttribute("aria-busy", "true");

        try {
            const response = await fetch(`${apiUrl}?skip=${currentOffset}&limit=${limit}`);
            if (!response.ok) {
                throw new Error("Failed to fetch posts");
            }
            const data = await response.json();

            for (const post of data.posts) {
                postsContainer.insertAdjacentHTML("beforeend", createPostHTML(post));
            }
            currentOffset += data.posts.length;

            loadMoreBtn.textContent = "Load more posts";
            if (!data.has_more) {
                loadMoreBtn.classList.add("d-none");
            }
        } catch (error) {
            console.error("Error loading posts:", error);
            loadMoreBtn.textContent = "Couldn't load posts. Try again";
        } finally {
            // Runs after a success or an error, so the button always works again
            loadMoreBtn.disabled = false;
            loadMoreBtn.classList.remove("btn-loading");
            loadMoreBtn.removeAttribute("aria-busy");
        }
    });
}
