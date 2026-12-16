module Jekyll
  class ScholarSitemapGenerator < Generator
    priority :low

    def generate(site)
      site.pages.each do |page|
        next unless page.url.start_with?("/bibliography/")

        entry = page.data["entry"]
        next unless entry.is_a?(Hash)

        page.data["sitemap"] = false unless indexable?(entry)
      end
    end

    private

    def indexable?(entry)
      authors = entry["author_array"]
      present?(entry["title"]) &&
        present?(entry["year"]) &&
        authors.is_a?(Array) &&
        !authors.empty? &&
        (present?(entry["abstract"]) || present?(entry["scholar_pdf"]))
    end

    def present?(value)
      !value.nil? && !value.to_s.strip.empty?
    end
  end
end
