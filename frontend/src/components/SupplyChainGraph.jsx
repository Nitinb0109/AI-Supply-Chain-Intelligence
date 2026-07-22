import {
  ReactFlow,
  MiniMap,
  Controls,
  Background,
} from "reactflow";

import "reactflow/dist/style.css";

export default function SupplyChainGraph({ nodes }) {
  if (!nodes || nodes.length === 0) {
    return (
      <div className="bg-slate-800 rounded-xl h-[500px] flex items-center justify-center">
        No graph available
      </div>
    );
  }

  const graphNodes = nodes.map((node, index) => ({
    id: node.id,
    position: {
      x: 150 * (index % 4),
      y: 120 * Math.floor(index / 4),
    },
    data: {
      label: `${node.name}\n(${node.type})`,
    },
  }));

  const graphEdges = [];

  for (let i = 0; i < graphNodes.length - 1; i++) {
    graphEdges.push({
      id: `e${i}`,
      source: graphNodes[i].id,
      target: graphNodes[i + 1].id,
      animated: true,
    });
  }

  return (
    <div className="h-[500px] bg-slate-900 rounded-xl">

      <ReactFlow
        nodes={graphNodes}
        edges={graphEdges}
        fitView
      >
        <MiniMap />
        <Controls />
        <Background />
      </ReactFlow>

    </div>
  );
}