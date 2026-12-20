module Jekyll
  class PublicationPagination < Generator
    priority :normal

    PER_PAGE = 20

    def generate(site)
      total = site.pages.count { |page| page.is_a?(Jekyll::Scholar::Details) }
      raise 'No scholarly publication pages were generated' if total.zero?

      total_pages = (total.to_f / PER_PAGE).ceil
      site.pages.select { |page| page.data['publication_pagination'] }.each do |original|
        original.data['publication_page'] = 1
        original.data['publication_pages'] = total_pages

        (2..total_pages).each do |number|
          path = "#{original.url}page/#{number}/"
          page = PageWithoutAFile.new(site, site.source, path.delete_prefix('/'), 'index.html')
          page.data = original.data.dup
          page.data['permalink'] = path
          page.data['publication_page'] = number
          page.data['nav'] = false
          page.data['nav_en'] = false
          label = original.url.start_with?('/en/') ? 'Page' : 'Sayfa'
          page.data['title'] = "#{original.data['title']} – #{label} #{number}"
          page.data['description'] = "#{original.data['description']} #{label} #{number}."
          page.content = original.content
          site.pages << page
        end
      end
    end
  end

  class PaginatedBibliographyTag < Liquid::Tag
    def render(context)
      number = context['page']['publication_page'].to_i
      raise 'Publication page number is missing' if number < 1

      offset = (number - 1) * PublicationPagination::PER_PAGE
      Jekyll::Scholar::BibliographyTag.new(
        'bibliography', "-f papers -q @* --offset #{offset} --max #{PublicationPagination::PER_PAGE}", []
      ).render(context)
    end
  end
end

Liquid::Template.register_tag('paginated_bibliography', Jekyll::PaginatedBibliographyTag)
