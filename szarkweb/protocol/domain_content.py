"""
Innovative SZP Domain System

Provides multiple themed domains with different content types:
- szp.news: Tech news and articles
- szp.dev: Developer resources and documentation  
- szp.art: Creative content and ASCII art
- szp.data: Data visualizations and statistics
- szp.social: Social feed-style content
"""

import json
from datetime import datetime
from typing import Dict, List, Optional
from dataclasses import dataclass, asdict


@dataclass
class ContentItem:
    """Represents a content item in a domain."""
    id: str
    title: str
    content: str
    author: str
    timestamp: str
    tags: List[str]
    category: str


class DomainContentProvider:
    """Provides content for different SZP domains."""

    def __init__(self):
        """Initialize content providers."""
        self._news_content = self._init_news()
        self._dev_content = self._init_dev()
        self._art_content = self._init_art()
        self._data_content = self._init_data()
        self._social_content = self._init_social()

    def _init_news(self) -> List[ContentItem]:
        """Initialize tech news content."""
        return [
            ContentItem(
                id="news-001",
                title="SZP Protocol Reaches v1.0",
                content="""
╔══════════════════════════════════════════════════════════════╗
║              SZP PROTOCOL REACHES VERSION 1.0               ║
╚══════════════════════════════════════════════════════════════╝

After months of development, the Szark Protocol (SZP) has officially
reached version 1.0, marking a significant milestone in decentralized
web protocols.

KEY FEATURES:
• Text-based request/response architecture
• Multi-method support (GET, POST, PUT, DELETE)
• Extensible header system
• Built-in security considerations
• Browser implementations available

The protocol aims to provide a lightweight alternative to HTTP
for specialized applications and experimental networks.

WHAT'S NEXT:
- Binary content support
- Enhanced security layers
- Community-driven extensions
- Cross-platform tooling

Join the SZP community at szp://szp.dev/community
                """,
                author="Protocol Team",
                timestamp="2026-01-24T10:30:00",
                tags=["protocol", "release", "szp"],
                category="Technology"
            ),
            ContentItem(
                id="news-002",
                title="The Future of Decentralized Browsing",
                content="""
═══════════════════════════════════════════════════════════
     THE FUTURE OF DECENTRALIZED BROWSING
═══════════════════════════════════════════════════════════

As the web becomes increasingly centralized, alternative protocols
like SZP offer a glimpse into a different future - one where users
have more control and privacy.

CORE PRINCIPLES:
1. Transparency: Open protocol, open source
2. Simplicity: Easy to implement and understand
3. Extensibility: Plugin-based architecture
4. Privacy: Minimal data collection by design

The movement toward protocol-level innovation is gaining momentum,
with SZP leading the charge for text-first, human-readable
communication.

"The best protocols are the ones you can debug with a text editor."
- Protocol Philosophy

Read more at szp://szp.dev/philosophy
                """,
                author="Alex Chen",
                timestamp="2026-01-23T14:20:00",
                tags=["decentralization", "privacy", "future"],
                category="Opinion"
            )
        ]

    def _init_dev(self) -> List[ContentItem]:
        """Initialize developer content."""
        return [
            ContentItem(
                id="dev-001",
                title="SZP Protocol Specification",
                content="""
┌────────────────────────────────────────────────────────────┐
│          SZP/1.0 PROTOCOL SPECIFICATION                    │
└────────────────────────────────────────────────────────────┘

REQUEST FORMAT:
───────────────
REQUEST <METHOD> <PATH> SZP/1.0
Header-Name: Value
Header-Name: Value

[Optional Body]

METHODS:
• GET     - Retrieve resource
• POST    - Create/submit data
• PUT     - Update resource  
• DELETE  - Remove resource
• PATCH   - Partial update

RESPONSE FORMAT:
────────────────
RESPONSE <CODE> <TEXT> SZP/1.0
Content-Type: text/plain
Content-Length: <bytes>

[Body Content]

STATUS CODES:
• 200 OK           - Success
• 201 Created      - Resource created
• 400 Bad Request  - Invalid syntax
• 404 Not Found    - Resource missing
• 500 Server Error - Server failure

EXAMPLE:
────────
REQUEST GET /api/users/123 SZP/1.0
Accept: application/json
Authorization: Bearer token123

────────

RESPONSE 200 OK SZP/1.0
Content-Type: application/json
Content-Length: 85

{"id": 123, "name": "User", "role": "developer"}

Full spec: szp://szp.dev/docs/spec
                """,
                author="Protocol Documentation",
                timestamp="2026-01-20T09:00:00",
                tags=["documentation", "api", "spec"],
                category="Documentation"
            ),
            ContentItem(
                id="dev-002",
                title="Building Your First SZP Server",
                content="""
╔═══════════════════════════════════════════════════════╗
║      BUILDING YOUR FIRST SZP SERVER                   ║
╚═══════════════════════════════════════════════════════╝

A minimal SZP server can be built in under 100 lines of code!

STEP 1: Parse Requests
──────────────────────
def parse_request(raw_data):
    lines = raw_data.decode().split('\\r\\n')
    method, path, protocol = lines[0].split()
    headers = {}
    # Parse headers...
    return Request(method, path, headers)

STEP 2: Route Handling
───────────────────────
routes = {
    '/': handle_index,
    '/api/data': handle_data,
    '/docs': handle_docs
}

def handle_request(request):
    handler = routes.get(request.path, handle_404)
    return handler(request)

STEP 3: Generate Response
──────────────────────────
def create_response(status, body):
    response = f"RESPONSE {status} SZP/1.0\\r\\n"
    response += f"Content-Length: {len(body)}\\r\\n"
    response += f"\\r\\n{body}"
    return response.encode()

STEP 4: Run Server
──────────────────
server = socket.socket()
server.bind(('0.0.0.0', 9042))
server.listen()

while True:
    client, addr = server.accept()
    # Handle request...

That's it! See full tutorial at szp://szp.dev/tutorials
                """,
                author="DevTeam",
                timestamp="2026-01-22T11:45:00",
                tags=["tutorial", "server", "python"],
                category="Tutorial"
            )
        ]

    def _init_art(self) -> List[ContentItem]:
        """Initialize art and creative content."""
        return [
            ContentItem(
                id="art-001",
                title="ASCII Gallery: Digital Dreams",
                content="""
╔═══════════════════════════════════════════════════════╗
║           ASCII GALLERY: DIGITAL DREAMS               ║
╚═══════════════════════════════════════════════════════╝

    ⠀⠀⠀⠀⠀⣀⣤⣶⣾⣿⣿⣿⣿⣿⣷⣶⣤⣀⠀⠀⠀⠀⠀
    ⠀⠀⢀⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⡀⠀⠀
    ⠀⣰⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣆⠀
    ⢠⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡄
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
    ⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿
    ⠈⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠁
    ⠀⠀⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⠀⠀
    ⠀⠀⠀⠈⠛⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠛⠁⠀⠀⠀
    ⠀⠀⠀⠀⠀⠀⠈⠙⠛⠿⠿⠿⠿⠿⠟⠛⠉⠀⠀⠀⠀⠀⠀

              "Digital Sunset Over Protocol City"
                  - Created in pure ASCII
                    by @ArtisticCoder

═══════════════════════════════════════════════════════════

Explore more at szp://szp.art/gallery
                """,
                author="ArtisticCoder",
                timestamp="2026-01-24T08:00:00",
                tags=["ascii", "art", "visual"],
                category="Visual Art"
            ),
            ContentItem(
                id="art-002",
                title="Code Poetry: The Loop",
                content="""
┌─────────────────────────────────────────────────────┐
│              CODE POETRY: THE LOOP                  │
└─────────────────────────────────────────────────────┘

    while True:
        # We iterate through moments
        time.sleep(1)
        
        if dreams.remaining() > 0:
            continue  # Keep dreaming
        
        else:
            # When dreams run out
            reality.load()
            break  # And face the dawn

    # But the loop never truly ends
    # For every end is a new beginning
    # And every break leads to another loop

        ∞

              "The Infinite Loop of Existence"
                   - Code Poetry Series
                      by @SyntaxPoet

Explore more code poetry: szp://szp.art/poetry
                """,
                author="SyntaxPoet",
                timestamp="2026-01-23T19:30:00",
                tags=["poetry", "code", "philosophy"],
                category="Literary"
            )
        ]

    def _init_data(self) -> List[ContentItem]:
        """Initialize data visualization content."""
        return [
            ContentItem(
                id="data-001",
                title="Protocol Adoption Statistics",
                content="""
╔══════════════════════════════════════════════════════╗
║        PROTOCOL ADOPTION STATISTICS Q1 2026         ║
╚══════════════════════════════════════════════════════╝

SZP IMPLEMENTATIONS BY LANGUAGE:
─────────────────────────────────
Python      ████████████████████ 45%
JavaScript  █████████████████ 38%
Go          ██████ 12%
Rust        ██ 5%

ACTIVE SERVERS WORLDWIDE:
─────────────────────────
Total Servers: 2,847
  • North America: 1,234
  • Europe: 892
  • Asia: 543
  • Other: 178

TRAFFIC GROWTH (Last 6 Months):
────────────────────────────────
Jan  ▁
Feb  ▃
Mar  ▅
Apr  ▆
May  ▇
Jun  █  (Current)

MOST POPULAR ENDPOINTS:
───────────────────────
1. /api/data       2,453,123 req/day
2. /welcome          845,234 req/day
3. /docs/spec        234,567 req/day
4. /community        189,432 req/day
5. /news             156,789 req/day

📊 Real-time stats: szp://szp.data/live
                """,
                author="Analytics Team",
                timestamp="2026-01-24T12:00:00",
                tags=["statistics", "data", "analytics"],
                category="Data"
            )
        ]

    def _init_social(self) -> List[ContentItem]:
        """Initialize social feed content."""
        return [
            ContentItem(
                id="social-001",
                title="Community Updates",
                content="""
┌──────────────────────────────────────────────────────┐
│              SZPWEB COMMUNITY FEED                   │
└──────────────────────────────────────────────────────┘

@protocol_dev  •  2h ago
──────────────────────────────
Just pushed a major update to the SZP parser! Now 40%
faster with better error handling. Check it out! 🚀

❤️ 234   💬 45   🔄 89


@web_architect  •  4h ago
──────────────────────────────
Working on a decentralized DNS alternative for SZP.
Imagine: szp://my-custom-domain/path

Who's interested in collaborating?

❤️ 567   💬 123   🔄 234


@creative_coder  •  6h ago
──────────────────────────────
Created an ASCII art renderer that works purely over
SZP! Check out szp://szp.art/renderer

❤️ 892   💬 234   🔄 445


@data_wizard  •  8h ago
──────────────────────────────
New analytics dashboard live at szp://szp.data/dash

Real-time protocol statistics, server health, and more!

❤️ 445   💬 67   🔄 178

───────────────────────────────────────────────────────
💬 Join the conversation: szp://szp.social/post
                """,
                author="Community",
                timestamp="2026-01-24T14:30:00",
                tags=["social", "community", "updates"],
                category="Social"
            )
        ]

    def get_domain_content(self, domain: str) -> Optional[str]:
        """
        Get content for a specific domain.

        Args:
            domain: Domain name (e.g., 'szp.news', 'szp.dev')

        Returns:
            Formatted content string or None
        """
        content_map = {
            'szp.news': self._news_content,
            'szp.dev': self._dev_content,
            'szp.art': self._art_content,
            'szp.data': self._data_content,
            'szp.social': self._social_content,
        }

        items = content_map.get(domain)
        if not items:
            return None

        # Format as feed
        output = f"\n╔{'═' * 60}╗\n"
        output += f"║  {domain.upper():^58}  ║\n"
        output += f"╚{'═' * 60}╝\n\n"

        for item in items:
            output += f"┌{'─' * 60}┐\n"
            output += f"│ {item.title[:58]:<58} │\n"
            output += f"├{'─' * 60}┤\n"
            output += f"│ By: {item.author:<53} │\n"
            output += f"│ Tags: {', '.join(item.tags):<51} │\n"
            output += f"└{'─' * 60}┘\n\n"
            output += "View with: szp://{}/item/{}\n\n".format(domain, item.id)

        return output

    def get_item(self, domain: str, item_id: str) -> Optional[str]:
        """
        Get specific content item.

        Args:
            domain: Domain name
            item_id: Item identifier

        Returns:
            Item content or None
        """
        content_map = {
            'szp.news': self._news_content,
            'szp.dev': self._dev_content,
            'szp.art': self._art_content,
            'szp.data': self._data_content,
            'szp.social': self._social_content,
        }

        items = content_map.get(domain)
        if not items:
            return None

        for item in items:
            if item.id == item_id:
                return item.content

        return None
