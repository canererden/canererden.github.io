require 'fileutils'

Jekyll::Hooks.register :site, :post_write do |site|
  site.pages.each do |page|
    entry = page.data['entry']
    filename = page.data['scholar_pdf_file'] || (entry['scholar_pdf'] if entry.is_a?(Hash))
    next if filename.nil? || filename == ''

    unless filename.is_a?(String) && filename.match?(/\A[\p{Alnum}_.-]+\.pdf\z/i) && page.url.end_with?('/')
      raise "Invalid Scholar PDF filename or page URL: #{filename.inspect} on #{page.url}"
    end

    source = site.in_source_dir('assets', 'pdf', filename)
    unless File.file?(source) && File.size(source) <= 5_000_000 && File.binread(source, 5) == '%PDF-'
      raise "Scholar PDF is missing, invalid, or exceeds 5 MB: #{source}"
    end

    destination = site.in_dest_dir(page.url.delete_prefix('/'), filename)
    if File.exist?(destination) && !FileUtils.compare_file(source, destination)
      raise "Scholar PDF destination conflicts with an existing file: #{destination}"
    end
    FileUtils.mkdir_p(File.dirname(destination))
    FileUtils.cp(source, destination)
  end
end
