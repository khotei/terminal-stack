-- Options are automatically loaded before lazy.nvim startup
-- Default LazyVim options that are always set:
-- https://github.com/LazyVim/LazyVim/blob/main/lua/lazyvim/config/options.lua
-- Add any additional options here.

local opt = vim.opt

opt.termguicolors = false -- paint in the terminal's (Rex's) ANSI palette, not 24-bit hex (plugins/colorscheme.lua)
opt.cursorline = false -- on only in file windows, underlined (config/autocmds.lua); CursorLine stays the lists' bar

opt.number = false -- off by default; toggle on demand with <leader>ul / uL
opt.relativenumber = false -- both number columns off; LazyVim turns both on by default
opt.wrap = true -- soft-wrap long lines by default; LazyVim ships it off
opt.scrolloff = 8 -- keep cursor 8 lines from the screen edge
opt.confirm = true -- ask to save instead of failing on :q with unsaved changes
