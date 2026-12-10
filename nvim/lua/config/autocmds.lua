-- Autocmds are automatically loaded on the VeryLazy event
-- Default LazyVim autocmds:
-- https://github.com/LazyVim/LazyVim/blob/main/lua/lazyvim/config/autocmds.lua
-- Add any additional autocmds here.

-- Underline the line under the cursor in file windows only. `cursorline` stays off
-- globally, so a terminal or a plugin's window never gets the lists' grey CursorLine bar;
-- a file window draws CursorLine as CursorLineFile (plugins/colorscheme.lua).
local ours = "CursorLine:CursorLineFile"
local function file_cursorline(win)
  if vim.api.nvim_win_get_config(win).relative ~= "" then
    return -- floats: pickers, previews, hovers
  end
  local entries = vim.split(vim.wo[win].winhighlight, ",", { trimempty = true })
  local has = vim.list_contains(entries, ours)
  if vim.bo[vim.api.nvim_win_get_buf(win)].buftype == "" then
    vim.wo[win].cursorline = true
    if not has then
      table.insert(entries, ours)
      vim.wo[win].winhighlight = table.concat(entries, ",")
    end
  elseif has then
    -- a terminal, help or a plugin's buffer in a window that was a file's, or split from
    -- one (a split copies its options): take back ours, keep the rest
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
-- this file loads on VeryLazy, after the windows of `nvim <file>` are open
for _, win in ipairs(vim.api.nvim_list_wins()) do
  file_cursorline(win)
end
