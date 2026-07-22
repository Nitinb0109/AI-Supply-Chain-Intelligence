import {
  ReactFlow,
  Background,
  Controls,
  MiniMap,
} from "reactflow";

import "reactflow/dist/style.css";

export default function HistoricalNodes({ nodes = [] }) {
  if (nodes.length === 0) {
    return (
      <div className="bg-slate-800 rounded-xl h-[500px] flex items-center justify-center text-slate-400">
        No historical nodes available
      </div>
    );
  }

  // Convert backend nodes into React Flow nodes
  const flowNodes = nodes.map((node, index) => ({
    id: node.id,
    position: {
      x: (index % 3) * 250,
      y: Math.floor(index / 3) * 150,
    },
    data: {
      label: (
        <div className="text-center">
          <div className="font-semibold">{node.name}</div>
          <div className="text-xs text-gray-500">{node.type}</div>
        </div>
      ),
    },
  }));

  // Temporary edges (replace later with backend edges)
  const flowEdges = flowNodes.slice(0, -1).map((node, index) => ({
    id: `e${index}`,
    source: node.id,
    target: flowNodes[index + 1].id,
    animated: true,
  }));

  return (
    <div className="bg-slate-800 rounded-xl p-2 h-[500px]">
      <h2 className="text-xl font-semibold text-white p-4">
        Supply Chain Graph
      </h2>

      <div className="h-[430px] rounded-lg overflow-hidden">
        <ReactFlow
          nodes={flowNodes}
          edges={flowEdges}
          fitView
        >
          <MiniMap />
          <Controls />
          <Background />
        </ReactFlow>
      </div>
    </div>
  );
}