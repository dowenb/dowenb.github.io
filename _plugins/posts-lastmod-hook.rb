#!/usr/bin/env ruby
#
# Check for changed posts

# Commits with "[skip lastmod]" in their message do not count as updates to a post.
Jekyll::Hooks.register :posts, :post_init do |post|

  commit_num = `git rev-list --count --invert-grep --fixed-strings --grep="[skip lastmod]" HEAD "#{ post.path }"`

  if commit_num.to_i > 1
    lastmod_date = `git log -1 --invert-grep --fixed-strings --grep="[skip lastmod]" --pretty="%ad" --date=iso "#{ post.path }"`
    post.data['last_modified_at'] = lastmod_date
  end

end
