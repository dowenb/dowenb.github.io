# Chirpy leaves heading links unnamed, and names the links to the next and previous posts without their titles.
Jekyll::Hooks.register [:documents, :pages], :post_render do |page|
  next unless page.output_ext == ".html"

  page.output = page.output
    .gsub('class="anchor text-muted"', '\0 aria-label="Link to this section"')
    .gsub('class="btn btn-outline-primary disabled"', '\0 aria-hidden="true"')
    .gsub(/aria-label="(Older|Newer)"(?=\s*>\s*<p>(?!-<)(.*?)<\/p)/m) do
      way, title = $1, $2
      %(aria-label="#{way}: #{title.gsub('"', '&quot;')}")
    end
end
