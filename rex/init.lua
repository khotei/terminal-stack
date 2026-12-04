-- Rex resets a zoomed block when focus moves, and has no setting to keep it. These actions
-- carry the zoom over to the newly focused block, as Zellij's fullscreen does.

local function active_window(sid)
  local v = rex.call("session.view", { session_id = sid })
  for _, w in ipairs(v.windows) do
    if w.window_id == v.active_window_id then
      return w
    end
  end
end

local function focus_keep_zoom(ctx, direction)
  local sid = ctx.session_id
  local was_zoomed = active_window(sid).zoomed_block_id ~= nil
  rex.call("session.focus_direction", { session_id = sid, direction = direction, wrap = false })
  -- zoom = true, not a toggle: pane.zoom toggles and would unzoom on a no-op move at an edge.
  if was_zoomed then
    rex.call("session.zoom_block", { session_id = sid, zoom = true })
  end
end

for _, d in ipairs({ "left", "right", "up", "down" }) do
  rex.action({
    name = "focus_keep_zoom_" .. d,
    title = "Focus " .. d .. " (keep zoom)",
    run = function(ctx)
      focus_keep_zoom(ctx, d)
    end,
  })
end

rex.bind("alt+cmd+left", "focus_keep_zoom_left")
rex.bind("alt+cmd+right", "focus_keep_zoom_right")
rex.bind("alt+cmd+up", "focus_keep_zoom_up")
rex.bind("alt+cmd+down", "focus_keep_zoom_down")
