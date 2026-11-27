funcprot(0); // Allow function redefinition without warning

function root1(G, box, text)
    // Plot the root locus of the transfer function G
    evans(G);
    xgrid(); // Enable grid on the plot

    a = gca(); // Get current axes handle

    // If 'box' is not 0, apply axis limits and show the box
    if box ~= 0 then
        a.box = "on";
        a.data_bounds = box;
    end

    // Remove legend (if it exists)
    if size(a.children, '*') >= 1 then
        a.children(1).visible = 'off';
    end

    // Set plot title
    xtitle(text);
endfunction
