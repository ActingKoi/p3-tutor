import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()

def r(a, b):
    global s
    assert a in s, a[:60]
    s = s.replace(a, b, 1)

AE = 'https://anthropic.com/engineering/effective-context-engineering-for-ai-agents'
r('Its <dfn>context</dfn> is "the set of tokens included when sampling from a large-language model" (<a href="' + AE + '">Anthropic Engineering</a>).',
  'Its <dfn>context</dfn> is the set of tokens the model gets to read while it writes its answer (<a href="' + AE + '">Anthropic Engineering</a>).')
r("and the model's own output, including any thinking.</p>",
  "and the model's own output. In your assistant, the manual pages, the calendar results and the booking rules all compete for the same slots.</p>")
r('<text x="400" y="166">notes the character writes</text>', '<text x="400" y="166">the character\'s own replies</text>')
r("and the character's notes take up slots too.", "and the character's own replies take up slots too.")
r("loot and notes the character writes.", "loot and the character's own replies.")
r('<dt>Loot and written notes</dt>', '<dt>Loot and own replies</dt>')
r('so the window grows at every step.</p>',
  'so the window grows at every step. In your assistant, a single booking question can take four or five steps, and every step resends the manual page fetched earlier.</p>\n    <p>Two words to pin down. A <dfn>run</dfn> is one request, from the student\'s question to the final answer. A <dfn>session</dfn> is one visit, which may hold several runs. Between steps, your program\'s transcript list carries the history. Between sessions, that list and the window are gone unless your program saves something (section 5).</p>')
r('A ten-step run does not cost ten times one step; it costs the sum of ten ever-longer requests.',
  'A ten-step run costs the sum of ten ever-longer requests, more than ten times the first one.')
r('a cache read costs 0.1 times the base input price, a 5-minute cache write 1.25 times, and a 1-hour write 2 times (for default models). Your system prompt',
  're-reading a cached start costs 0.1 times the normal input price. Your system prompt')
i = s.index('Two more facts to know.')
j = s.index('</p>', i) + 4
s = s[:i] + 'One more fact: cached tokens "still occupy the window"; caching changes the price, not the size (<a href="https://platform.claude.com/docs/en/build-with-claude/context-windows">Context windows</a>). Check current prices on the provider\'s pricing page before you estimate your budget; this lesson gives no dollar figures.</p>\n    <aside class="note">Probably not on the exam: the cache write prices and the extra charge for very long prompts. Skip them unless you are costing your budget.</aside>' + s[j:]
r('The research says otherwise. Anthropic calls', "Anthropic's guidance says otherwise. It calls")
i = s.index('<p>Also, a window has a hard edge.')
j = s.index('</ul>', i) + 5
s = s[:i] + '<p>Two ways to keep a long run lean, for example by dropping a finished calendar lookup but keeping a booking you just confirmed:</p>\n    <ul>\n      <li><dfn>Compaction</dfn> means "summarizing its contents, and reinitiating a new context window with the summary".</li>\n      <li><dfn>Tool result clearing</dfn>, removing old tool outputs from the transcript once they have been used, is "one of the safest lightest touch forms of compaction".</li>\n    </ul>' + s[j:]
r('\n        <dt>Emptying a used pouch</dt><dd>is like <strong>tool result clearing</strong>: remove a result the model has already used.</dd>', '')
r('Claude asks for a file operation (view, create, str_replace, insert, delete or rename, all inside a <code>/memories</code> folder) and your application runs it, so memory "lives entirely in your application." Later sessions pick the same notes up when they use the same tool setup and your handler reads the same store.',
  'Claude asks for a file operation, such as view or create, inside a <code>/memories</code> folder, and your application runs it, so memory "lives entirely in your application". Your <dfn>handler</dfn>, the Python function that carries out those requests, reads and writes the notes; later sessions find them there.')
r('and only what the model chooses to write.</dd>', 'and only what the model chooses to write. The quest log of section 2 is likewise lost when the game closes unless it is written to the chest.</dd>')
r("The standard recipe, from Anthropic's <a href=\"https://www.anthropic.com/engineering/contextual-retrieval\">Contextual Retrieval</a> post, has these steps.",
  "A common recipe, as Anthropic's <a href=\"https://www.anthropic.com/engineering/contextual-retrieval\">Contextual Retrieval</a> post describes it, has these steps.")
r('Next, index them so you can search: embeddings (numbers that capture meaning) plus BM25 (keyword matching).',
  'Next, make them searchable. Embeddings (search by meaning) and BM25 (search by keywords) are two ways to do this; you do not need their internals.')
r(' A related habit is to keep "lightweight identifiers (file paths, stored queries, web links, etc.)" in context and load the data "at runtime using tools" (<a href="' + AE + '">Anthropic Engineering</a>).', '')
r('<p>How many chunks? In Anthropic', '<aside class="note">Probably not on the exam: the test numbers in the next paragraph. Skip them if short on time.</aside>\n    <p>How many chunks? In Anthropic')
r('A librarian at the map room shelf', 'A librarian at the library shelf')
r('A librarian understands the question. A search can', 'A librarian understands the question. A search looks up matches in an index and can')
r("<li>Call 3. Sam's saved note arrives", "<li>Call 3. (The docs have Claude check memory first; it comes third here to keep the story simple.) Sam's saved note arrives")
for n in ['1. The context window', '2. Every step resends everything', '3. What resending costs', '4. Keeping the window lean', '5. Notes as memory between sessions', '6. Retrieval from a long manual']:
    r(n + ' <span class="section-time">4 min', n + ' <span class="section-time">3 min')
r('Worked example and practice <span class="section-time">5 min', 'Worked example and practice <span class="section-time">4 min')
i = s.index('<p>On Claude Haiku 5.5 a prompt passes')
j = s.index('<p class="feedback"', i)
s = s[:i] + '''<p>A run repeats the same 30,000-token start on 6 calls. Why can caching that start save money?</p>
        <ul class="choices">
          <li><button type="button" data-correct="false" data-why="Cached tokens still count toward the window.">It removes those tokens from the context window</button></li>
          <li><button type="button" data-correct="true" data-why="Later reads of the repeated start are billed at a fraction of the normal input price.">Repeat reads of that start are billed at a lower price</button></li>
          <li><button type="button" data-correct="false" data-why="The model still reads them on every call.">The model stops needing to read it on later calls</button></li>
        </ul>
        ''' + s[j:]
r('Why does a 10-step agent run cost more than ten times a 1-step run?', 'Why can a 10-step agent run cost more than ten times a 1-step run?')
open(p, 'w', encoding='utf-8').write(s)
print('ok')
