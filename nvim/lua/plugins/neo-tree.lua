return {
  "nvim-neo-tree/neo-tree.nvim",
  -- `nvim <dir>` starts like a bare `nvim` in that dir: the dashboard, not the tree.
  -- Replaces LazyVim's init, which loads neo-tree when argv(0) is a directory. Netrw is
  -- off and buffer 1 unnamed, else netrw lists the dir and Snacks skips a named buffer.
  init = function()
    local dir = vim.fn.argv(0)
    if vim.fn.argc() == 1 and vim.fn.isdirectory(dir) == 1 then
      vim.cmd.cd(vim.fn.fnameescape(dir))
      vim.cmd("%argdelete")
      vim.api.nvim_buf_set_name(0, "")
      vim.g.loaded_netrwPlugin = 1
    end
  end,
  opts = {
    window = { position = "right" },
  },
}
