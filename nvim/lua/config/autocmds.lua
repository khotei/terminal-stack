-- Autocmds are automatically loaded on the VeryLazy event
-- Default LazyVim autocmds:
-- https://github.com/LazyVim/LazyVim/blob/main/lua/lazyvim/config/autocmds.lua
-- Add any additional autocmds here.

-- cursorline per file window, not in options.lua: a terminal or plugin window must not get the lists' CursorLine bar
local ours = "CursorLine:CursorLineFile"
local function file_cursorline(win)
  local float = vim.api.nvim_win_get_config(win).relative ~= "" -- pickers, previews, hovers
  local entries = vim.split(vim.wo[win].winhighlight, ",", { trimempty = true })
  local has = vim.list_contains(entries, ours)
  if not float and vim.bo[vim.api.nvim_win_get_buf(win)].buftype == "" then
    vim.wo[win].cursorline = true
    if not has then
      table.insert(entries, ours)
      vim.wo[win].winhighlight = table.concat(entries, ",")
    end
  elseif has then
    -- a new window copies the options of the file window it opened from: take back ours, keep the rest
    vim.wo[win].cursorline = false
    vim.wo[win].winhighlight = table.concat(
      vim.tbl_filter(function(e)
        return e ~= ours
      end, entries),
      ","
    )
  end
end

vim.api.nvim_create_autocmd({ "BufWinEnter", "FileType", "TermOpen" }, {
  group = vim.api.nvim_create_augroup("file_cursorline", { clear = true }),
  callback = function()
    file_cursorline(vim.api.nvim_get_current_win())
  end,
})
-- with no file argument this file loads on VeryLazy, after `-c`, stdin or a session (`nvim -S`) opened windows
for _, win in ipairs(vim.api.nvim_list_wins()) do
  file_cursorline(win)
end
